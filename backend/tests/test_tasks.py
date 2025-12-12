"""Task endpoint tests."""

import pytest
from httpx import AsyncClient


async def get_auth_token(client: AsyncClient, test_user_data: dict) -> str:
    """Helper to register and get auth token."""
    await client.post("/api/v1/auth/register", json=test_user_data)
    login_response = await client.post(
        "/api/v1/auth/login",
        data={
            "username": test_user_data["email"],
            "password": test_user_data["password"],
        },
    )
    return login_response.json()["access_token"]


@pytest.mark.asyncio
async def test_create_task_success(
    client: AsyncClient, test_user_data: dict, test_task_data: dict
):
    """Test successful task creation."""
    token = await get_auth_token(client, test_user_data)

    response = await client.post(
        "/api/v1/tasks",
        json=test_task_data,
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == test_task_data["title"]
    assert data["description"] == test_task_data["description"]
    assert data["completed"] is False
    assert "id" in data
    assert "created_at" in data


@pytest.mark.asyncio
async def test_create_task_unauthenticated(client: AsyncClient, test_task_data: dict):
    """Test task creation without authentication."""
    response = await client.post("/api/v1/tasks", json=test_task_data)

    assert response.status_code == 401


@pytest.mark.asyncio
async def test_create_task_without_description(
    client: AsyncClient, test_user_data: dict
):
    """Test task creation with only title."""
    token = await get_auth_token(client, test_user_data)

    response = await client.post(
        "/api/v1/tasks",
        json={"title": "Task without description"},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Task without description"
    assert data["description"] is None


@pytest.mark.asyncio
async def test_create_task_empty_title(client: AsyncClient, test_user_data: dict):
    """Test task creation with empty title."""
    token = await get_auth_token(client, test_user_data)

    response = await client.post(
        "/api/v1/tasks",
        json={"title": ""},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 422  # Validation error


@pytest.mark.asyncio
async def test_list_tasks_empty(client: AsyncClient, test_user_data: dict):
    """Test listing tasks when none exist."""
    token = await get_auth_token(client, test_user_data)

    response = await client.get(
        "/api/v1/tasks",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["tasks"] == []
    assert data["total"] == 0


@pytest.mark.asyncio
async def test_list_tasks_with_tasks(
    client: AsyncClient, test_user_data: dict, test_task_data: dict
):
    """Test listing tasks when tasks exist."""
    token = await get_auth_token(client, test_user_data)

    # Create some tasks
    await client.post(
        "/api/v1/tasks",
        json=test_task_data,
        headers={"Authorization": f"Bearer {token}"},
    )
    await client.post(
        "/api/v1/tasks",
        json={"title": "Second task"},
        headers={"Authorization": f"Bearer {token}"},
    )

    response = await client.get(
        "/api/v1/tasks",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert len(data["tasks"]) == 2
    assert data["total"] == 2


@pytest.mark.asyncio
async def test_list_tasks_filter_completed(
    client: AsyncClient, test_user_data: dict, test_task_data: dict
):
    """Test filtering tasks by completion status."""
    token = await get_auth_token(client, test_user_data)

    # Create a task
    create_response = await client.post(
        "/api/v1/tasks",
        json=test_task_data,
        headers={"Authorization": f"Bearer {token}"},
    )
    task_id = create_response.json()["id"]

    # Mark it complete
    await client.patch(
        f"/api/v1/tasks/{task_id}",
        json={"completed": True},
        headers={"Authorization": f"Bearer {token}"},
    )

    # Create another incomplete task
    await client.post(
        "/api/v1/tasks",
        json={"title": "Incomplete task"},
        headers={"Authorization": f"Bearer {token}"},
    )

    # Filter by completed=true
    response = await client.get(
        "/api/v1/tasks?completed=true",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert len(data["tasks"]) == 1
    assert data["tasks"][0]["completed"] is True


@pytest.mark.asyncio
async def test_get_task_success(
    client: AsyncClient, test_user_data: dict, test_task_data: dict
):
    """Test getting a specific task."""
    token = await get_auth_token(client, test_user_data)

    # Create task
    create_response = await client.post(
        "/api/v1/tasks",
        json=test_task_data,
        headers={"Authorization": f"Bearer {token}"},
    )
    task_id = create_response.json()["id"]

    # Get task
    response = await client.get(
        f"/api/v1/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == test_task_data["title"]


@pytest.mark.asyncio
async def test_get_task_not_found(client: AsyncClient, test_user_data: dict):
    """Test getting a non-existent task."""
    token = await get_auth_token(client, test_user_data)

    response = await client.get(
        "/api/v1/tasks/00000000-0000-0000-0000-000000000000",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 404


@pytest.mark.asyncio
async def test_update_task_success(
    client: AsyncClient, test_user_data: dict, test_task_data: dict
):
    """Test updating a task."""
    token = await get_auth_token(client, test_user_data)

    # Create task
    create_response = await client.post(
        "/api/v1/tasks",
        json=test_task_data,
        headers={"Authorization": f"Bearer {token}"},
    )
    task_id = create_response.json()["id"]

    # Update task
    response = await client.put(
        f"/api/v1/tasks/{task_id}",
        json={"title": "Updated Title", "description": "Updated description"},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["description"] == "Updated description"


@pytest.mark.asyncio
async def test_toggle_task_completion(
    client: AsyncClient, test_user_data: dict, test_task_data: dict
):
    """Test toggling task completion status."""
    token = await get_auth_token(client, test_user_data)

    # Create task
    create_response = await client.post(
        "/api/v1/tasks",
        json=test_task_data,
        headers={"Authorization": f"Bearer {token}"},
    )
    task_id = create_response.json()["id"]
    assert create_response.json()["completed"] is False

    # Mark complete
    response = await client.patch(
        f"/api/v1/tasks/{task_id}",
        json={"completed": True},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True

    # Mark incomplete
    response = await client.patch(
        f"/api/v1/tasks/{task_id}",
        json={"completed": False},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["completed"] is False


@pytest.mark.asyncio
async def test_delete_task_success(
    client: AsyncClient, test_user_data: dict, test_task_data: dict
):
    """Test deleting a task."""
    token = await get_auth_token(client, test_user_data)

    # Create task
    create_response = await client.post(
        "/api/v1/tasks",
        json=test_task_data,
        headers={"Authorization": f"Bearer {token}"},
    )
    task_id = create_response.json()["id"]

    # Delete task
    response = await client.delete(
        f"/api/v1/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 204

    # Verify deleted
    get_response = await client.get(
        f"/api/v1/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert get_response.status_code == 404


@pytest.mark.asyncio
async def test_delete_task_not_found(client: AsyncClient, test_user_data: dict):
    """Test deleting a non-existent task."""
    token = await get_auth_token(client, test_user_data)

    response = await client.delete(
        "/api/v1/tasks/00000000-0000-0000-0000-000000000000",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 404


@pytest.mark.asyncio
async def test_task_data_isolation(client: AsyncClient, test_task_data: dict):
    """Test that users can only see their own tasks."""
    # Create first user and task
    user1_data = {
        "email": "user1@example.com",
        "password": "password123",
        "confirm_password": "password123",
    }
    token1 = await get_auth_token(client, user1_data)

    create_response = await client.post(
        "/api/v1/tasks",
        json=test_task_data,
        headers={"Authorization": f"Bearer {token1}"},
    )
    task_id = create_response.json()["id"]

    # Create second user
    user2_data = {
        "email": "user2@example.com",
        "password": "password123",
        "confirm_password": "password123",
    }
    await client.post("/api/v1/auth/register", json=user2_data)
    login_response = await client.post(
        "/api/v1/auth/login",
        data={
            "username": user2_data["email"],
            "password": user2_data["password"],
        },
    )
    token2 = login_response.json()["access_token"]

    # User2 should not see user1's tasks
    list_response = await client.get(
        "/api/v1/tasks",
        headers={"Authorization": f"Bearer {token2}"},
    )
    assert list_response.status_code == 200
    assert len(list_response.json()["tasks"]) == 0

    # User2 should not be able to access user1's task
    get_response = await client.get(
        f"/api/v1/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token2}"},
    )
    assert get_response.status_code == 403

    # User2 should not be able to update user1's task
    update_response = await client.put(
        f"/api/v1/tasks/{task_id}",
        json={"title": "Hacked!"},
        headers={"Authorization": f"Bearer {token2}"},
    )
    assert update_response.status_code == 403

    # User2 should not be able to delete user1's task
    delete_response = await client.delete(
        f"/api/v1/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token2}"},
    )
    assert delete_response.status_code == 403
