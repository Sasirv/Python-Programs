#REVERSE WORDS IN A STRING

s=input()
l=list(s.strip().split())
l=l[::-1]
r=" ".join(l)
print(r)
