"""2004 photos warped to the 2014 frame with starink/old_photo.py (disk only), pictures go to a scratch folder"""
import sys; sys.path[:0]=["starink"]; import old_photo as o; from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(o.one,o.m.PG))
    print([(p,None if r is None else len(r),e) for p,r,e in R])
