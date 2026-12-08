import networkx as nx

graph = nx.DiGraph()

graph.add_node("Article 1", type="Article")
graph.add_node("Maria Gomez", type="Person")
graph.add_node("Northwind Logistics", type="Organization")
graph.add_node("Denver", type="Location")

graph.add_node("Article 2", type="Article")
graph.add_node("Mohammed Saif", type="Person")
graph.add_node("Duck Creek", type="Organization")
graph.add_node("Bengaluru", type="Location")

graph.add_edge("Maria Gomez", "Northwind Logistics", relation="worksAt")
graph.add_edge("Northwind Logistics", "Denver", relation="locatedIn")
graph.add_edge("Article 1", "Maria Gomez", relation="mentions")
graph.add_edge("Article 1", "Northwind Logistics", relation="mentions")

graph.add_edge("Mohammed Saif", "Duck Creek", relation="worksAt")
graph.add_edge("Duck Creek", "Bengaluru", relation="locatedIn")
graph.add_edge("Article 2", "Mohammed Saif", relation="mentions")
graph.add_edge("Article 2", "Duck Creek", relation="mentions")

print("Graph edges:")
for source, target, data in graph.edges(data=True):
    print(source, "--", data["relation"], "->", target)


def find_organizations(person):
    organizations = []

    for article in graph.predecessors(person):
        if graph.nodes[article]["type"] == "Article":
            for node in graph.successors(article):
                if graph.nodes[node]["type"] == "Organization":
                    organizations.append(node)

    return organizations


person = input("\nEnter a person's name: ")

if person in graph and graph.nodes[person]["type"] == "Person":
    print("Organizations mentioned with", person, ":", find_organizations(person))
else:
    print("Person not found in the graph.")