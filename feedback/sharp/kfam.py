"""k-family part of crit.py (naked exteriors), run alone."""
src=open('crit.py').read();i=src.index("    for k2 in");exec(src[:src.index("if __name__")],globals());import textwrap;exec(textwrap.dedent(src[i:]),globals())
