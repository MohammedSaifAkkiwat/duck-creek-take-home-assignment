# News Article Entity Extraction

Submitted by: Mohammed Saif Akkiwat
B.Tech CSE, VIT Vellore (2026) · [GitHub](https://github.com/MohammedSaifAkkiwat) · [LinkedIn](https://www.linkedin.com/in/mohammed-saif-akkiwat/) · mohammedsaifakkiwat@gmail.com

My solution to the take-home assignment for the Associate AI Engineer role at Duck Creek Technologies.
Part A cleans a small list of news articles and counts them per topic per calendar week. Part B evaluates an LLM's entity extraction and models the entities as a knowledge graph.

## Project structure

```
.
├── data/
│   └── articles.json               # input articles for Part A
├── screenshots/                    # output screenshots for each part
│   ├── part_a_clean_news_article.png
│   ├── part_b1_evals.png
│   └── part_b2_knowledge_graph.png
├── part_a_clean_news_article.py    # Part A: cleaning + weekly counts
├── part_b1_evals.py                # Part B1: precision, recall, F1
├── part_b2_knowledge_graph.py      # Part B2: knowledge graph + query
├── requirements.txt
└── README.md
```

## How to run

I used Python 3.10. The only library needed is `networkx`.

```bash
pip install -r requirements.txt

python part_a_clean_news_article.py
python part_b1_evals.py
python part_b2_knowledge_graph.py
```

The Part B2 script asks for a person's name. Try `Maria Gomez` or `Mohammed Saif`.

## Part A: Cleaning and weekly counts

### Approach

- Load the articles from `data/articles.json`.
- Trim the titles and lowercase the topics, so `Local` and `local` count as the same topic.
- Parse each date. I try `YYYY-MM-DD` first and fall back to `MM/DD/YYYY`.
- Remove duplicates by title (case-insensitive) and keep the first copy.
- For each article, find the Monday of its week and count articles per topic for that week.

### Output

| Week starting (Monday) | Topic    | Articles |
|------------------------|----------|----------|
| 2026-07-27             | local    | 1        |
| 2026-08-03             | business | 2        |
| 2026-08-03             | sports   | 1        |

There are 5 articles in the input. After removing the duplicate "City Council Approves New Transit Line", 4 are left.

![Part A output](screenshots/part_a_clean_news_article.png)

### Assumptions

- I read `08/01/2026` as MM/DD/YYYY, so it is 1 August, not 8 January. It has the same title as the `2026-08-01` article, so it is a duplicate of that article.
- I detect duplicates by title only, ignoring case.
- Weeks start on Monday, and I label each week by its Monday date. So Saturday 1 August goes in the week of 27 July, and Sunday 9 August goes in the week of 3 August.

## Part B1: Evaluating the LLM extraction

Text: *"Maria Gomez, CEO of Northwind Logistics, announced a partnership with the city of Denver."*

|               | Reference           | LLM output                  |
|---------------|---------------------|-----------------------------|
| People        | Maria Gomez         | Maria Gomez                 |
| Organizations | Northwind Logistics | Northwind Logistics, Denver |
| Locations     | Denver              | (empty)                     |

I compare each entity as a (type, name) pair. An entity only counts as correct if both the name and the type match.

### Scores

| Metric    | Value      |
|-----------|------------|
| Precision | 2/3 = 0.67 |
| Recall    | 2/3 = 0.67 |
| F1        | 0.67       |

- **Precision** = correct entities / entities the LLM returned. It shows how much of what the LLM said is right.
- **Recall** = correct entities / entities in the reference. It shows how much of the right answer the LLM found.

![Part B1 output](screenshots/part_b1_evals.png)

### The error

The LLM found all three names but labelled Denver as an Organization instead of a Location. This one mistake counts twice:

- `(Organization, Denver)` is a false positive, so precision goes down.
- `(Location, Denver)` is missing, which is a false negative, so recall goes down.

### Which errors matter more

In this case the wrong type matters more. If I build the knowledge graph from this output, Denver becomes an Organization node. Then I can't create the `Northwind Logistics -locatedIn-> Denver` link, and a search for companies in Denver returns nothing. Wrong data that looks correct is harder to notice than missing data.

In general:
- Precision matters more when the results feed decisions directly, because a wrong fact gets acted on.
- Recall matters more when the goal is to find everything for a person to review, because a missed entity never gets seen.

You could also argue that "the city of Denver" here means the city government, which is an organization, since it is the partner in the deal. So the LLM's answer is not completely unreasonable. This shows that the labelling rules need to be clear about cases like this.

## Part B2: Knowledge graph

I built a directed graph with NetworkX. Each node has a `type` (Article, Person, Organization, Location), and each edge has a `relation`.

| Edge                                       | Example                                       |
|--------------------------------------------|-----------------------------------------------|
| Person -worksAt-> Organization             | Maria Gomez -> Northwind Logistics            |
| Organization -locatedIn-> Location         | Northwind Logistics -> Denver                 |
| Article -mentions-> Person / Organization  | Article 1 -> Maria Gomez, Northwind Logistics |

Article 1 is the sentence from Part B1. I added Article 2 (Mohammed Saif, Duck Creek, Bengaluru) so the query can be tested with more than one article.

### Query

The function `find_organizations(person)` works in 2 steps:

1. Find the articles that mention the person (incoming `mentions` edges).
2. From those articles, collect the nodes of type Organization (outgoing `mentions` edges).

### Sample output

```
Enter a person's name: Maria Gomez
Organizations mentioned with Maria Gomez : ['Northwind Logistics']

Enter a person's name: Mohammed Saif
Organizations mentioned with Mohammed Saif : ['Duck Creek']
```

If the name is not in the graph, it prints `Person not found in the graph.`

![Part B2 output](screenshots/part_b2_knowledge_graph.png)

## What I would improve

- Extract the entities from raw article text automatically (for example with spaCy or an LLM) instead of adding them to the graph by hand.
- Use unique IDs for nodes instead of names, because two different people can have the same name.
- Test the evaluation on more sentences, not just one, to get a more reliable score.
