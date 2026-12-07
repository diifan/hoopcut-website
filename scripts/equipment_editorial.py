"""Individually authored revisions for pages flagged by the December 7 audit."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():
 result={}
 for line in (ROOT/'content/studio-equipment/revised-editorial.tsv').read_text().splitlines():
  if not line.strip():continue
  keyword,lead,title1,body1,title2,body2,question,answer=line.split('|')
  assert keyword not in result,keyword
  result[keyword]={'lead':lead,'checks':[(title1,body1),(title2,body2)],'faq':(question,answer)}
 assert len(result)==113,len(result)
 return result
REVISIONS=load()
