from .activation import router as activation_router

def setup_routers(dp):
    dp.include_router(activation_router)