# AI travel planner
A knowledge-based prototype: city, duration, budget and attraction preferences are inputs. Wikidata supplies real entity identifiers, labels and attraction categories through SPARQL. A rule-based ranking prioritizes preferred categories, then lower estimated cost; a greedy allocator schedules up to two attractions per day within budget. Each result retains its source URI.

Run `pip install requests`, then `python planner.py Hyderabad --days 2 --budget 5000 --interests museum park`. Run `python -m unittest -v` for offline tests. Live endpoint access requires internet; the tests mock the API response and do not establish live endpoint availability. The first city search match is used; ambiguous names may need disambiguation. Costs are illustrative INR assumptions, not verified prices; the planner does not check hours, routes, hotels, food recommendations or bookings. It is a heuristic planner, not a globally optimal itinerary solver.

Knowledge base: https://www.wikidata.org/ ; query service: https://query.wikidata.org/ ; API: https://www.wikidata.org/w/api.php
