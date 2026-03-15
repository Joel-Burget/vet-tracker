from database.queries import run_query


def main():

    users = run_query("SELECT * FROM clients")

    for user in users:
        print(user)


if __name__ == "__main__":
    main()