import os,sys
X=os.path.expanduser('~/Projects/GCS.SM3-Restored/experiments'); sys.path[:0]=[X+'/t1/tools']; import sxasm
b=sxasm.assemble(open(sys.argv[1]).read()); open(sys.argv[2],'wb').write(b); print(len(b))
