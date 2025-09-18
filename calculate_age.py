from datetime import datetime
nam_sinh = input("nhap năm sinh cua ban: ")
nam_sinh = int(nam_sinh)

this_year = datetime.now().year
tuoi = this_year - nam_sinh

print("tuoi cua ban là",tuoi)