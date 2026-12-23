import tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
from modules.assessment import load_questions
import database.db as db
import config
APP=str(Path(__file__).resolve().parents[1]/"app.py")
class UI(unittest.TestCase):
    def test_full_flow_and_module_isolation(self):
        with tempfile.TemporaryDirectory() as d,patch.object(db,"DB_PATH",Path(d)/"test.db"),patch.object(config,"DEMO_SCOPE","local"),patch.object(config,"AI_PROVIDER","demo"):
            at=AppTest.from_file(APP,default_timeout=30).run();self.assertFalse(at.exception)
            at.sidebar.radio[0].set_value("Asesmen diagnostik").run()
            at.button[0].click().run();self.assertTrue(at.warning)
            for i,q in enumerate(load_questions("M01","diagnostik")):
                at.radio(key="DEMO-001_"+q["id"]).set_value(q["answer"] if i<2 else next(x for x in q["options"] if x!=q["answer"]))
            at.button[0].click().run();self.assertFalse(at.exception)
            self.assertEqual(db.get_results("DEMO-001","M01")[0]["score"],40)
            at.sidebar.radio[0].set_value("Materi ICARE").run();self.assertFalse(at.exception)
            at.sidebar.radio[0].set_value("Chatbot").run()
            at.chat_input[0].set_value("sampel").run();self.assertFalse(at.exception)
            self.assertEqual(len(at.chat_message),2)
            for kind in ["formatif","sumatif"]:
                at.sidebar.radio[0].set_value("Asesmen "+kind).run()
                for q in load_questions("M01",kind):at.radio(key="DEMO-001_"+q["id"]).set_value(q["answer"])
                at.button[0].click().run();self.assertFalse(at.exception)
            at.sidebar.radio[0].set_value("Dashboard").run();self.assertFalse(at.exception)
            self.assertEqual(len(db.get_results("DEMO-001","M01")),3)
            at.sidebar.selectbox[1].set_value("M02").run(); self.assertFalse(at.exception)
            self.assertEqual(db.get_results("DEMO-001","M02"),[])
            for module in [f"M{i:02}" for i in range(1,9)]:
                at.sidebar.selectbox[1].set_value(module).run()
                at.sidebar.radio[0].set_value("Materi ICARE").run()
                self.assertFalse(at.exception,module)
    def test_session_scope(self):
        with tempfile.TemporaryDirectory() as d,patch.object(db,"DB_PATH",Path(d)/"test.db"),patch.object(config,"DEMO_SCOPE","session"):
            a=AppTest.from_file(APP).run();b=AppTest.from_file(APP).run()
            self.assertFalse(a.exception);self.assertFalse(b.exception)
            self.assertNotEqual(a.session_state["demo_uuid"],b.session_state["demo_uuid"])
