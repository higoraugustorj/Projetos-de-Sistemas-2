linguagens_frontend = ["HTML", "CSS", "JavaScript", "HTML", "TypeScript"]
linguagens_backend = ["Python", "Java", "JavaScript", "C#", "PHP"]
ferramentas_devops = ["Docker", "Kubernetes", "Jenkins"]

set_frontend = set(linguagens_frontend)
set_backend = set(linguagens_backend)
fset_devops = frozenset(ferramentas_devops)

front_back_intersection = set_frontend.intersection(set_backend)
front_back_union = set_frontend.union(set_backend)
front_only = set_frontend.difference(set_backend)

print("\nLinguagens tanto em Frontend quanto em Backend:")
for linguagem in front_back_intersection:
    print(linguagem)

print("\nTodas as linguagens:")
for linguagem in front_back_union:
    print(linguagem)

print("\nLinguagens que são apenas Frontend:")
for linguagem in front_only:
    print(linguagem)

print("\nset_frontend é superconjunto de fset_devops: ", set_frontend.issuperset(fset_devops))