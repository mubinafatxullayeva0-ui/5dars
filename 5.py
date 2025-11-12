set1 = {"Artel", "Alif", "Yandex", "Google", "Meta"}
set2 = {"Google", "Apple", "Amazon", "Meta"}
set3 = {"Alibaba", "Uzum", "Meta", "Google", "Amazon"}
umumiy = set1 & set2 & set3
faqat_birinchi = set1.difference(set2.union(set3))

print(umumiy)
print(faqat_birinchi)
