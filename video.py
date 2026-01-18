import gspread

gc = gspread.service_account(filename="creds.json")

sh = gc.open("Sípok").worksheet("sípfajták")

# print(sh.get('A1'))
# print(sh.acell("A2").value)
# print(sh.cell(3,1).value)
# print(sh.get("A1:B5"))
print(sh.get_all_records())
sh.update_cell(2, 3, "nem síp")