import gspread


LIST_RANGE = "A2:B7"
EMAIL_RANGE = f"C2:C{LIST_RANGE[-1]}"


def normalizer(names):
    norm_names = []
    for full_name in names:
        norm_full_name = []
        for name in full_name:
            name = name.lower()
            name = (name.replace("á", "a")
            .replace("é", "e")
            .replace("í", "i")
            .replace("ó", "o")
            .replace("ö", "o")
            .replace("ő", "o")
            .replace("ú", "u")
            .replace("ü", "u")
            .replace("ű", "u"))
            norm_full_name.append(name)
        norm_names.append(norm_full_name)
    return norm_names


def email_address_maker(norm_names):
    email_list = []
    for full_name in norm_names:
        email = [f"{full_name[0]}.{full_name[1]}@x_mail.com"]
        email_list.append(email)
    return email_list


def main():
    gc = gspread.service_account(filename="creds.json")
    sh = gc.open("diakok").sheet1
    email_list = email_address_maker(normalizer(sh.get(LIST_RANGE)))
    sh.update(email_list, EMAIL_RANGE)
    sh.update_cell(1, 3, "email cím")

main()