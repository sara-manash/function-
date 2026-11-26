def common_friends(list1, list2):
    common = set(list1) & set(list2)
    return list(common)
    return sorted(common)

def only_first(list1, list2):
    only_first = set(list1) - set(list2)
    return list(only_first)
    return sorted(only_first)



ali = ["Aysel", "Murad", "Leyla", "Elvin"]
vali = ["Leyla", "Nigar", "Aysel", "Kamal"]
print(common_friends(ali, vali))
print(only_first(ali, vali))