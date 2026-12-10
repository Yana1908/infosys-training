#match ;foo' only if it is follwed by bar
import re

pattern = r"foo(?=bar)"
text = "foobar"
match = re.search(pattern, text)
print("Match found" if match else "No match found")

#define a pattern to mtch a lowercase letter followed by one or more digit

import re

pattern = r"^[a-z][0-9]+$"

string = "a123"

if re.match(pattern, string):
    print("Pattern matched")
else:
    print("Pattern not matched")


import re
txt="price is $100 and $1000"
pattern = r"\$\d+"
result=re.findall(pattern,txt)
print(result)    


import re
patttern=r"^[a-zA-z0-9_.+-]]+@[a-zA-z0-9-]+\[a-zA-z0-9-.]+$"
text="ironman@starkindustries.com"
match=re.match(pattern,text)
print(f"Input:{text}\nValid Email:[bool(match)]")
text="ironman#atarkindustries.com"
match=re.match(pattern,text)
print(f"Input:[text] \nValid Email:[bool(match)]")