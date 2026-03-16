from backend.schemas import EventRequest, EventResponse

class CommunityEventsAgent:

    def __init__(self):
        # Mock event data
        self.events = [
            {
                "name": "PITCH XPO",
                "date": "25 March 2026",
                "location": "Hyderabad",
                "attendees": 120
            },
            {
                "name": "Zynk Founder Meetup",
                "date": "10 April 2026",
                "location": "Bangalore",
                "attendees": 80
            }
        ]

    def pre_filter(self, query: str) -> bool:
        blocked_words = ["spam", "irrelevant"]
        return not any(word in query.lower() for word in blocked_words)

    def generate_response(self, request: EventRequest):

        if not self.pre_filter(request.user_query):
            return {"response_text": "Query not allowed."}

        query = request.user_query.lower()

        if "update" in query:
            event = self.events[0]
            response = f"{event['name']} will happen on {event['date']} in {event['location']}. Expected attendees: {event['attendees']}."

        elif "summary" in query:
            total = sum(e["attendees"] for e in self.events)
            response = f"We currently have {len(self.events)} upcoming community events with about {total} expected attendees."

        elif "events" in query:
            names = ", ".join(e["name"] for e in self.events)
            response = f"Upcoming community events: {names}"

        else:
            response = "Please ask about event updates, summaries, or upcoming events."

        return {"response_text": response}