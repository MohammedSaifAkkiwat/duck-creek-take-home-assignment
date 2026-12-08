reference = [
    ("Person", "Maria Gomez"),
    ("Organization", "Northwind Logistics"),
    ("Location", "Denver"),
]

llm_output = [
    ("Person", "Maria Gomez"),
    ("Organization", "Northwind Logistics"),
    ("Organization", "Denver"),
]

correct = 0
for entity in llm_output:
    if entity in reference:
        correct += 1

precision = correct / len(llm_output)
recall = correct / len(reference)
f1 = 2 * precision * recall / (precision + recall)

print("Correct answers:", correct)
print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1 score:", round(f1, 2))

print("""
Explanation:
- Precision = correct answers / total answers given by the LLM = 2/3
  (how much of what the LLM said is right)
- Recall = correct answers / total answers in the reference = 2/3
  (how much of the correct answer the LLM found)

The error:
- The LLM found all three names but labelled Denver as an Organization instead of a Location.
- This one mistake lowers both scores: Denver as Organization is a wrong answer (hurts precision),
  and Denver as Location is missing (hurts recall).

Which error matters more:
- Here, the wrong type matters more. If this output is used to build a knowledge graph,
  Denver becomes an Organization, the link "Northwind Logistics -> locatedIn -> Denver"
  cannot be made, and searching for companies in Denver returns nothing.
  Wrong data that looks correct is harder to notice than missing data.
- In general: if results are used directly to make decisions, precision matters more.
  If the goal is to find everything for a person to review, recall matters more.
""")