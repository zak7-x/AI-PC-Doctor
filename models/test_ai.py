
from diagnosis.diagnosis_engine import diagnose_description


print("================================")
print("         AI PC DOCTOR")
print("================================")

problem = input("\nDescribe your computer problem: ")

result = diagnose_description(problem)


print("\nAI PC DOCTOR RESULTS")
print("----------------------------")

if "error" in result:

    print(result["error"])

else:

    print("\nPREDICTED CATEGORY")
    print(result["category"])

    print(
        "ANN probability:",
        str(result["category_probability"]) + "%"
    )

    print("\nSIMILAR PROBLEMS")

    if len(result["similar_problems"]) == 0:

        print("No sufficiently relevant matches found.")

    else:

        for index, item in enumerate(
            result["similar_problems"], start=1
        ):

            print("\nResult", index)

            print("Similar problem:")
            print(item["similar_problem"])

            print("\nSuggested response:")
            print(item["suggested_response"])

            print(
                "\nTF-IDF similarity:",
                str(item["similarity"]) + "%"
            )
