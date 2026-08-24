x = 20
h = 1e-5

def f(x):
    return (x**4)/4 - x**3 - x

def derivative(f, h=1e-5):
    def df(x):
        return((f(x+h)-f(x))/h)
    return df


from math import *

df1 = derivative(f, h=1e-5)
df2 = derivative(df1, h=1e-5)

y=0
while round(x, 5) != round(y, 5):
    y = x
    x = x - df1(x)/df2(x)
    print(x)