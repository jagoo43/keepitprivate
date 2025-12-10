class myclass:
    privatevar=78
    def privm(self):
        print("In  myclass")
    def h(self):
        print("private variable value is",myclass.privatevar)
f=myclass()
f.h()
