import csv

groups=["AUC", "Rhonthronz","DFA","Bhangra Freaks","Beat Demons"]
group_list = {g:[] for g in groups}
def main():
    with open("auditions.csv","r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["Name"]
            number = row["Contact Number"]
            year = row["Year"]

            selected_group=[g.strip() for g in row["Group"].split(", ")]
            for g in selected_group:
                group_list[g].append([name,number,year])

    for group, stu in group_list.items():
        filename=f"{group}.csv"
        with open(filename, "w", newline="") as f:
            writer=csv.writer(f)
            writer.writerow(["Name","Number","Year"])
            writer.writerows(stu)
        print(f"{group} created")

if __name__ == "__main__":
    main()