from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from sqlmodel import Session
from ...models.todo import Todo, TodoBase, PriorityEnum
from ...schemas.todo import (
    TodoRequest,
    TodoUpdateRequest,
    TodoResponse,
    TodoListResponse,
    TodoSingleResponse,
    TodoCreateResponse,
    SuccessResponse,
    ErrorResponse
)
from ...api.deps import get_db_session, get_current_user_id
from ...services.todo_service import (
    create_todo,
    get_user_todos,
    get_todo_by_id,
    update_todo,
    delete_todo
)

router = APIRouter()


@router.post("/todos", response_model=TodoCreateResponse)
async def create_new_todo(
    todo_request: TodoRequest,
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    try:
        # Create the todo with the authenticated user's ID
        todo = Todo(
            **todo_request.model_dump(),
            user_id=user_id
        )
        
        created_todo = await create_todo(db, todo)
        
        return TodoCreateResponse(
            success=True,
            data=TodoResponse(
                id=created_todo.id,
                user_id=created_todo.user_id,
                title=created_todo.title,
                description=created_todo.description,
                completed=created_todo.completed,
                priority=created_todo.priority,
                due_date=created_todo.due_date,
                created_at=created_todo.created_at,
                updated_at=created_todo.updated_at
            ),
            message="Todo created successfully"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("/todos", response_model=TodoListResponse)
async def list_user_todos(
    status_param: Optional[str] = Query(None, alias="status"),
    priority_param: Optional[PriorityEnum] = Query(None, alias="priority"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    try:
        # Convert status parameter to boolean if provided
        completed_status = None
        if status_param:
            if status_param.lower() == "completed":
                completed_status = True
            elif status_param.lower() == "pending":
                completed_status = False
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid status parameter. Use 'completed' or 'pending'"
                )
        
        todos = await get_user_todos(
            db, 
            user_id, 
            completed=completed_status, 
            priority=priority_param,
            limit=limit,
            offset=offset
        )
        
        todo_responses = [
            TodoResponse(
                id=todo.id,
                user_id=todo.user_id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                priority=todo.priority,
                due_date=todo.due_date,
                created_at=todo.created_at,
                updated_at=todo.updated_at
            ) for todo in todos
        ]
        
        return TodoListResponse(
            success=True,
            data=todo_responses,
            message="Todos retrieved successfully"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("/todos/{todo_id}", response_model=TodoSingleResponse)
async def get_single_todo(
    todo_id: str,
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    try:
        todo = await get_todo_by_id(db, todo_id, user_id)
        
        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )
        
        return TodoSingleResponse(
            success=True,
            data=TodoResponse(
                id=todo.id,
                user_id=todo.user_id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                priority=todo.priority,
                due_date=todo.due_date,
                created_at=todo.created_at,
                updated_at=todo.updated_at
            ),
            message="Todo retrieved successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.put("/todos/{todo_id}", response_model=TodoSingleResponse)
async def update_existing_todo(
    todo_id: str,
    todo_update: TodoUpdateRequest,
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    try:
        updated_todo = await update_todo(db, todo_id, user_id, todo_update)
        
        if not updated_todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found or not owned by user"
            )
        
        return TodoSingleResponse(
            success=True,
            data=TodoResponse(
                id=updated_todo.id,
                user_id=updated_todo.user_id,
                title=updated_todo.title,
                description=updated_todo.description,
                completed=updated_todo.completed,
                priority=updated_todo.priority,
                due_date=updated_todo.due_date,
                created_at=updated_todo.created_at,
                updated_at=updated_todo.updated_at
            ),
            message="Todo updated successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.delete("/todos/{todo_id}", response_model=SuccessResponse)
async def delete_existing_todo(
    todo_id: str,
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    try:
        success = await delete_todo(db, todo_id, user_id)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found or not owned by user"
            )
        
        return SuccessResponse(
            success=True,
            message="Todo deleted successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )