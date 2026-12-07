import json

main_counter = {}

bi_gram = {}
tri_gram = {}
quad_gram = {}
quin_gram = {}
sex_gram = {}
sept_gram = {}
oct_gram = {}
for i in range(7):
    with open(f'Grams_Dict{i}.json','r') as jsonfile:
        jsonData = json.load(jsonfile)
    for k in jsonData["tri_gram"]:
        if k in tri_gram:
            tri_gram[k] += jsonData["tri_gram"][k]
        else:
            tri_gram[k] = jsonData["tri_gram"][k]
    for k in jsonData["quad_gram"]:
            if k in quad_gram:
                quad_gram[k] += jsonData["quad_gram"][k]
            else:
                quad_gram[k] = jsonData["quad_gram"][k]
    for k in jsonData["quin_gram"]:
            if k in quin_gram:
                quin_gram[k] += jsonData["quin_gram"][k]
            else:
                quin_gram[k] = jsonData["quin_gram"][k]
    for k in jsonData["sex_gram"]:
            if k in sex_gram:
                sex_gram[k] += jsonData["sex_gram"][k]
            else:
                sex_gram[k] = jsonData["sex_gram"][k]
    for k in jsonData["sept_gram"]:
        if k in sept_gram:
            sept_gram[k] += jsonData["sept_gram"][k]
        else:
            sept_gram[k] = jsonData["sept_gram"][k]
    for k in jsonData["oct_gram"]:
        if k in oct_gram:
            oct_gram[k] += jsonData["oct_gram"][k]
        else:
            oct_gram[k] = jsonData["oct_gram"][k]
json_obj = {
    "tri_gram": dict(sorted(tri_gram.items(), key=lambda item: item[1],reverse=True)),
    "quad_gram" :dict(sorted(quad_gram.items(), key=lambda item: item[1],reverse=True)),
    "quin_gram": dict(sorted(quin_gram.items(), key=lambda item: item[1],reverse=True)),
    "sex_gram": dict(sorted(sex_gram.items(), key=lambda item: item[1],reverse=True)),
    "sept_gram": dict(sorted(sept_gram.items(), key=lambda item: item[1],reverse=True)),
    "oct_gram": dict(sorted(oct_gram.items(), key=lambda item: item[1],reverse=True)),
}
with open('Grams_Dict_Master.json','w') as jsonfile:
    json.dump(json_obj,jsonfile,indent=4)