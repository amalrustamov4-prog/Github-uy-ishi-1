odamlar = []


def malumot_kiritish():
    for i in range(8):
        print(f"\n{i+1}-odam")

        id = input("ID: ")
        ism = input("Ism: ")
        familiya = input("Familiya: ")
        sharif = input("Sharif: ")
        yosh = input("Yosh: ")

        odam = {
            "id": id,
            "ism": ism,
            "familiya": familiya,
            "sharif": sharif,
            "yosh": yosh
        }

        odamlar.append(odam)


def qidirish():
    qidiruv_id = input("\nID kiriting: ")

    for odam in odamlar:
        if odam["id"] == qidiruv_id:
            print("\n--- Ma'lumot ---")
            print("ID:", odam["id"])
            print("Ism:", odam["ism"])
            print("Familiya:", odam["familiya"])
            print("Sharif:", odam["sharif"])
            print("Yosh:", odam["yosh"])
            return

    print("Bunday ID topilmadi!")


def chiqarish():
    for odam in odamlar:
        print(odam)


def menu():
    malumot_kiritish()
    qidirish()


menu()