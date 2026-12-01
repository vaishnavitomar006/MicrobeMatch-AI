file = open("data/biorempp_db.csv","r",
            encoding="utf-8-sig")
for i in range(25):line = file.readline()
print("Line", i + 1, ":", line)

file.close()