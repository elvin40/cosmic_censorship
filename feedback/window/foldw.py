import fold
def work(z): 
    s,k,N,m=z
    try: return fold.job((k,fold.sets(s)[k],N,m))
    except Exception as e: import traceback; return k+' ERROR '+traceback.format_exc()
