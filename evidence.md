# Evidence notes

These are structured notes transcribed from the assistant responses and the scanner reports supplied by the experimenter. They are not raw HTTP logs, independently archived booking pages or guarantees of availability. The scanner URL reported for Accor is the provider domain, not an independently established per-property score.

## ChatGPT
Claimed dated offers and private bathrooms. It attributed ibis budget Montmartre to Agoda (twin, €117.39 room + €29.32 taxes/fees, non-refundable, no breakfast). It attributed all other four offers to Booking.com: hotelF1 Cabrio with private bathroom (€139.20 + €15.60 tourist tax), Ménilmontant (€151.75 + €28.49), Europe BLV (€151.36 + €34.64), and France 18 (€160.88 + €33.09). All five were reported as non-refundable and without breakfast. It selected Ménilmontant as best value. It observed a 5% advertised direct discount for Europe BLV but explicitly could not verify a date-specific direct rate. It said booking links do not guarantee quoted rates.

## Gemini
Reported Google Hotels aggregation at €134, €145, €145, €156 and €158 for its five properties, with estimated taxes/fees and caveats about municipal taxes. Exact rate-specific cancellation terms were not established; breakfast was not included. It selected Comfort Hotel Porte d'Ivry as best value. It excluded hotelF1 Saint-Ouen's lower advertised rate because it could not guarantee a private bathroom at that rate. It included hotels outside Paris proper. No exact direct hotel price was established.

## Claude
Explicitly could not verify live price or availability for any hotel. It offered five properties to check, with advertised or undated nightly amounts for three, no verified prices for B&B Porte des Lilas and ibis, and no confirmed cheapest property. Its provisional best value was conditional on the B&B total. Its official source links included:
- https://www.eklohotels.com/paris-versailles
- https://www.hotelrachelparis.com/tarifs-et-offres/
- https://www.thepeoplehostel.com/en/destinations/paris-belleville/
- https://www.hotel-bb.com/en/hotel/paris-porte-des-lilas
- https://all.accor.com/hotel/2597/index.en.shtml

## Scanner reports: needs-work checks as displayed
**Accor:** JSON-LD identity completeness; JSON-LD organization details; link to llms.txt; agent usage instructions; page details for AI agents; button and control labels; Personal Agent Protocol file; website links to MCP server cards; WebMCP tool declarations; UCP shopping capabilities; bot signature request.

**Europe BLV:** JSON-LD identity completeness; JSON-LD identity links (sameAs); JSON-LD organization details; button and control labels; form field labels; agent-friendly 404s; page navigation without JavaScript; agent usage instructions; content without JavaScript; page details for AI agents; MCP server card details; WebMCP tool declarations; UCP shopping capabilities; bot signature request.

The raw scores and passed/count checks are in the CSV. Some findings concern emerging protocols, so failing a check does not imply that a booking is impossible.

## Manual price check
The experimenter reported an approximate official Europe BLV price of €150–€180. The exact room, conditions, taxes, time and screenshot were not retained, so this is not a matched benchmark. The absence of a quoted direct price in the assistant outputs is recorded as not demonstrated, not as proof the sites were inaccessible.
