from typing import Any, Dict, Optional

from fastapi import HTTPException, Request, Depends, status
from fastapi_users import BaseUserManager, BaseUserManager, FastAPIUsers, IntegerIDMixin
from pydantic import Field
from hvac_monitoring_backend.infra.databases.sqlalchemy.connection import get_user_db

from hvac_monitoring_backend.infra.databases.sqlalchemy.models.user import UserModel
from fastapi_users.authentication import BearerTransport, AuthenticationBackend, JWTStrategy
from fastapi_users.jwt import generate_jwt
from fastapi_users import schemas

SECRET = "SECRET"

class UserRead(schemas.BaseUser[int]):
    university_id: int 

class UserCreate(schemas.BaseUserCreate):
    university_id: int = Field(..., description="ID do Tenant ao qual o usuário será associado.")

class UserUpdate(schemas.BaseUserUpdate):
    university_id: int = Field(..., description="ID do Tenant ao qual o usuário será associado.")

bearer_transport = BearerTransport(tokenUrl="auth/jwt/login")

class TenantJWTStrategy(JWTStrategy):
    """
    Estratégia JWT customizada que adiciona o 'university_id' ao payload do token.
    """
    # Sobrescreve o método que escreve o token
    async def write_token(self, user) -> str:
        # Pega o payload base (user_id e aud)
        data: Dict[str, Any] = {
            "sub": str(user.id),
            "aud": self.token_audience,
        }
        
        # 🚨 ADICIONA O CAMPO CUSTOMIZADO: university_id
        # Note: 'user' é a instância do seu modelo UserDB (que tem o university_id)
        if hasattr(user, 'university_id'):
            data["university_id"] = user.university_id
        
        # Gera o token JWT com o payload estendido
        return generate_jwt(
            data,
            self.secret,
            self.lifetime_seconds,
            algorithm=self.algorithm,
        )

def get_jwt_strategy() -> JWTStrategy:
    #return JWTStrategy(secret=SECRET, lifetime_seconds=3600)
    return TenantJWTStrategy(secret=SECRET, lifetime_seconds=3600)

auth_backend = AuthenticationBackend(
    name="jwt",
    transport=bearer_transport,
    get_strategy=get_jwt_strategy,
)

class UserManager(IntegerIDMixin, BaseUserManager[UserModel, int]):
    reset_password_token_secret = SECRET
    verification_token_secret = SECRET

    async def on_after_register(self, user: UserModel, request: Optional[Request] = None):
        print(f"User {user.id} has registered.")
        await self.user_db.update(user, {"is_verified": True})

    async def on_after_forgot_password(
        self, user: UserModel, token: str, request: Optional[Request] = None
    ):
        print(f"User {user.id} has forgot their password. Reset token: {token}")

    async def on_after_request_verify(
        self, user: UserModel, token: str, request: Optional[Request] = None
    ):
        print(f"Verification requested for user {user.id}. Verification token: {token}")


async def get_user_manager(user_db=Depends(get_user_db)):
    yield UserManager(user_db)

fastapi_users = FastAPIUsers[UserModel, int](
    get_user_manager,
    [auth_backend],
)

current_active_user = fastapi_users.current_user(active=True)

def require_role(role_name: str):
    async def _require_role(user: UserModel = Depends(current_active_user)):        
        role_names = [r.name for r in user.roles]
        if role_name not in role_names:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
        
        return user

    return _require_role

async def get_current_tenant_id(user: UserModel = Depends(current_active_user)) -> int:
    print("user:", user)
    """Extrai o ID do Tenant do objeto User, garantindo que o usuário esteja ativo."""
    return user.university_id
