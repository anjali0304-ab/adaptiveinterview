import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend.session_service import InterviewSessionService

service = InterviewSessionService()

print("Starting session...")
try:
    result = service.start_session(
        user_id="123",
        name="Test Candidate",
        mode="text",
        skills=["Python"],
    )
    print("Result:", result)
except Exception as e:
    import traceback
    traceback.print_exc()
