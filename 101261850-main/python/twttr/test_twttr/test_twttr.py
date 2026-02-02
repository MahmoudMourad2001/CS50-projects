from twttr import shorten


def test_shorten():
  assert shorten ("world") == "wrld"
  assert shorten ("yelow") == "ylw"
  assert shorten ("expert") == "xprt"
  assert shorten ("play") == "ply"
  assert shorten ("Play") == "Ply"
  assert shorten ("3play") == "3ply"
  assert shorten ("#play") == "#ply"
  assert shorten ("plAy") == "ply"
  assert shorten ("...plAy") == "...ply"





