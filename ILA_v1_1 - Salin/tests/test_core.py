import tempfile,unittest
from pathlib import Path
from unittest.mock import patch,Mock
from modules.knowledge import load_modules,retrieve
from modules.assessment import load_questions,grade,KINDS
from modules.adaptive import profile,determine_level
from modules.chatbot import ask
from modules.providers import OllamaProvider,GeminiProvider
from modules.analytics import competency_summary
from database.db import init_db,save_result,get_results
from plugins.registry import PluginRegistry
import config

class Core(unittest.TestCase):
    def test_curriculum(self):
        mods=load_modules();self.assertEqual(len(mods),8)
        for m in mods:
            self.assertTrue(m["reference"]);self.assertTrue(m["worked_example"]["steps"])
            self.assertEqual(set(m["activities"]),{"Dasar","Menengah","Lanjut"})
    def test_bank_and_scoring(self):
        ids=set();stems=set()
        for m in load_modules():
            for kind in KINDS:
                qs=load_questions(m["id"],kind);self.assertEqual(len(qs),5)
                for q in qs:
                    self.assertNotIn(q["id"],ids);ids.add(q["id"])
                    self.assertNotIn(q["question"],stems);stems.add(q["question"])
                    self.assertEqual(len(set(q["options"])),4)
                    self.assertIn(q["answer"],q["options"])
                a={q["id"]:q["answer"] for q in qs}
                self.assertEqual(grade(qs,a)[0],100)
                a[qs[0]["id"]]=next(x for x in qs[0]["options"] if x!=qs[0]["answer"])
                self.assertEqual(grade(qs,a)[0],80)
                with self.assertRaises(ValueError): grade(qs,{})
        self.assertEqual(len(ids),120)
    def test_bounds(self):
        for s,l in [(0,"Dasar"),(59.9,"Dasar"),(60,"Menengah"),(79.9,"Menengah"),(80,"Lanjut"),(100,"Lanjut")]:self.assertEqual(determine_level(s),l)
    def test_adaptation(self):
        self.assertEqual(profile([])["level"],"Belum dinilai")
        r=[dict(kind="diagnostik",score=40),dict(kind="sumatif",score=100)]
        self.assertEqual(profile(r)["score"],40)
        r += [dict(kind="formatif",score=x) for x in (0,60,80,100)]
        self.assertEqual(profile(r)["score"],80)
    def test_database(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"test.db";init_db(p)
            q=load_questions("M01","diagnostik");s,details=grade(q,{i["id"]:i["answer"] for i in q})
            save_result("A","M01","diagnostik",s,details,p)
            save_result("A","M02","sumatif",60,[],p)
            self.assertEqual(len(get_results("A",path=p)),2)
            r=get_results("A","M01",p);self.assertEqual(r[0]["score"],100)
            self.assertEqual(get_results("B",path=p),[])
            self.assertTrue(all(x["Persentase benar"]==100 for x in competency_summary(r)))
    def test_retrieval(self):
        self.assertEqual(retrieve("M03","median")[0]["id"],"M03-S2")
        self.assertTrue(all(r["id"].startswith("M07-") for r in retrieve("M07","median")))
    def test_demo_every_module(self):
        for m in load_modules():
            r=ask(m["sections"][0]["keywords"][0],"Dasar",m["id"])
            self.assertTrue(r.text); self.assertTrue(all(x.startswith(m["id"]) for x in r.source_ids))
    @patch("modules.chatbot.get_provider",side_effect=RuntimeError)
    def test_fallback(self,mock):
        self.assertEqual(ask("mean","Dasar","M03","ollama").mode,"Fallback demo")
    @patch("requests.post")
    def test_ollama(self,post):
        post.return_value.json.return_value={"message":{"content":"Petunjuk"}}
        self.assertEqual(OllamaProvider().generate("sys",[],"uji"),"Petunjuk")
    @patch("google.genai.Client")
    def test_gemini(self,client):
        with patch.object(config,"GEMINI_API_KEY","dummy-test"),patch.object(config,"GEMINI_MODEL","dummy-model"):
            client.return_value.models.generate_content.return_value=Mock(text="Petunjuk")
            self.assertEqual(GeminiProvider().generate("sys",[],"uji"),"Petunjuk")
    def test_plugin(self):
        r=PluginRegistry();r.register("test",lambda:1);self.assertEqual(r.run("test"),1)
