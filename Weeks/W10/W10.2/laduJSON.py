import json
n = "\n"

#1
def json_reader(fail):
    with open(fail, "r", encoding="utf-8") as js:
        loaded = json.load(js)
        size = len(loaded)
        
        for index in range(size):
            element = loaded[index]
            yield element


#2
def laoseis(fail):
    for element in json_reader(fail):
        if element["laoseis"] == 0:
            print(element,2*n)


#3
def min_max(fail):
    hmax = float("-inf")
    hmin = float("inf")
    
    for el in json_reader(fail):
        if  el["hind_km_ta"] > hmax:
            hmax = el["hind_km_ta"]
            dmax = el
        if el["hind_km_ta"] < hmin:
            hmin = el["hind_km_ta"]
            dmin = el
            
    print(f"max: {hmax}{n}{dmax}{2*n}min: {hmin}{n}{dmin}{2*n}")
    
    
#4
def json_writer(uusfail, fail):
    lst = []
    for element in json_reader(fail):
        if element["km_maar"] == 22.0:
            element["km_maar"] = 24
        lst.append(element)
        
    with open(uusfail, "w", encoding="utf-8") as js:
        json.dump(lst, js)
    