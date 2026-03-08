the_bools = [0,1,0,0,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,1]

# Your code here

def funcion(num):
        if num ==0:
            return "woko"
        if num ==1:
            return "wiki"

result=list(map(funcion,the_bools))

print(result)