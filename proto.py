import gspread

gc = gspread.service_account(filename="creds.json")

sh = gc.open("email_cim").worksheet("tablazat")
sh.update_cell(1, 3, "email cím")
sh.get all records,for sh: row:sh[index], col: 3, update cell, value: f"{sh[vezeteknev]}.{sh[keresztnev]}@x_mail.com"
+ ékezetek elvonása