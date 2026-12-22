from clerk_backend_api import Clerk
from app.core.config import setting

clerk = Clerk(bearer_auth=setting.CLERK_SECRET_KEY)

