import laduJSON as module
n = "\n"
fail = "tooted.json"
uusfail = "tooted24.json"

reader = module.json_reader(fail)



module.laoseis(fail)
print(n)
module.min_max(fail)
module.json_writer(uusfail, fail)
