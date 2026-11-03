class Demo:
    def __init__(self,name:str):
        print("init: name:",name)

    def __call__(self, *args, **kwargs):
        print(args)
        print("====")
        print(kwargs)

demo = Demo("zs")
demo("a","b",c=10,d=20)
