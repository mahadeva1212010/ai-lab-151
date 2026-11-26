def resolve(c1, c2):
    for x in c1:
        for y in c2:
            if x == "~" + y or y == "~" + x:
                return (c1 - {x}) | (c2 - {y})
    return None


# Knowledge Base
clauses = [
    {"~food(Peanuts)", "likes(John,Peanuts)"},
    {"~eats(Anil,Peanuts)", "killed(Anil)", "food(Peanuts)"},
    {"eats(Anil,Peanuts)"},
    {"alive(Anil)"},
    {"~alive(Anil)", "~killed(Anil)"},

    # Negation of the query
    {"~likes(John,Peanuts)"}
]

# Resolution
while True:
    new_clauses = []

    for i in range(len(clauses)):
        for j in range(i + 1, len(clauses)):
            result = resolve(clauses[i], clauses[j])

            if result is not None:
                if len(result) == 0:
                    print("Empty clause found!")
                    print("Query is PROVED")
                    exit()

                if result not in clauses and result not in new_clauses:
                    new_clauses.append(result)

    if not new_clauses:
        print("Query cannot be proved")
        break

    clauses.extend(new_clauses)