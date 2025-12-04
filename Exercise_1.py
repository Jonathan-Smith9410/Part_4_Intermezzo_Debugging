# original bugged code:
# # def say_hello(name):
#     return "hello {name}"

# Debugged code:
# Added f to retrun function

def say_hello(name):
    return f"hello {name}"

print(say_hello("kay"))

# Intended output:
#
# > say_hello("kay")
# => "hello kay"