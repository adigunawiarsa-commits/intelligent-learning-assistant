from modules.adaptive import LEVELS
from modules.knowledge import get_module
def learning_plan(module_id,level):
    m=get_module(module_id)
    return dict(objectives=m["objectives"],strategy=LEVELS[level][0],steps=[
      "Introduction: tujuan dan diagnostik",
      "Connection: kasus kontekstual",
      "Application: materi, simulasi dan chatbot",
      "Reflection: formatif dan refleksi",
      "Extension: remedial/pengayaan, sumatif"])
