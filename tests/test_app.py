def test_get_activities(client):
    response = client.get("/activities")

    assert response.status_code == 200
    activities = response.json()
    assert "Chess Club" in activities
    assert isinstance(activities["Chess Club"]["participants"], list)


def test_signup_for_activity(client):
    response = client.post("/activities/Chess Club/signup?email=test.student@mergington.edu")

    assert response.status_code == 200
    assert response.json()["message"] == "Signed up test.student@mergington.edu for Chess Club"

    activities_response = client.get("/activities")
    assert "test.student@mergington.edu" in activities_response.json()["Chess Club"]["participants"]


def test_duplicate_signup_returns_400(client):
    client.post("/activities/Chess Club/signup?email=test.student@mergington.edu")
    response = client.post("/activities/Chess Club/signup?email=test.student@mergington.edu")

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up"


def test_unregister_from_activity(client):
    response = client.delete("/activities/Chess Club/signup?email=michael@mergington.edu")

    assert response.status_code == 200
    assert response.json()["message"] == "Removed michael@mergington.edu from Chess Club"

    activities_response = client.get("/activities")
    assert "michael@mergington.edu" not in activities_response.json()["Chess Club"]["participants"]


def test_unregister_non_signed_up_student_returns_404(client):
    response = client.delete("/activities/Chess Club/signup?email=noone@mergington.edu")

    assert response.status_code == 404
    assert response.json()["detail"] == "Student is not signed up"
