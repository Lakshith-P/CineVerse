from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    app_name:str='CineVerse'; secret_key:str='dev-only-change-me'; database_url:str='sqlite:///./cineverse.db'
    frontend_origins:str='http://localhost:5173,http://127.0.0.1:5173,http://localhost:5174,http://127.0.0.1:5174'
    groq_api_key:str=''; groq_model:str='llama-3.3-70b-versatile'
    gemini_api_key:str=''; gemini_model:str='gemini-2.0-flash'
    openrouter_api_key:str=''; openrouter_model:str='meta-llama/llama-3.3-70b-instruct:free'
    ollama_base_url:str='http://localhost:11434'; ollama_model:str='llama3.2'; ai_budget_usd:float=0
    model_config=SettingsConfigDict(env_file='.env',extra='ignore')
settings=Settings()
