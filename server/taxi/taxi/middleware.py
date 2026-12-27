from urllib.parse import parse_qs

from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from channels.db import database_sync_to_async
from rest_framework_simplejwt.exceptions import TokenError

from channels.auth import AuthMiddlewareStack
from rest_framework_simplejwt.tokens import AccessToken

User = get_user_model()


class TokenAuthMiddleware:
    def __init__(self, inner):
        self.inner = inner

    @database_sync_to_async
    def resolve_user(self, token):
        if token:
            try:
                user_id = AccessToken(token)['id']
                return User.objects.get(id=user_id, is_active=True)
            except (TokenError, KeyError, TypeError, ValueError, User.DoesNotExist):
                pass
        return AnonymousUser()

    async def __call__(self, scope, receive, send):
        query = parse_qs(scope.get('query_string', b'').decode(errors='replace'))
        user = await self.resolve_user(query.get('token', [None])[0])
        return await self.inner(dict(scope, user=user), receive, send)


def TokenAuthMiddlewareStack(inner):
    return TokenAuthMiddleware(AuthMiddlewareStack(inner))
