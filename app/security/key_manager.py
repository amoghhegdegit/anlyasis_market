import os
import json
from cryptography.fernet import Fernet
from app.config import Config

class SecureKeyManager:
    """
    Manages API keys securely using local encryption.
    Keys are stored encrypted in a local file and never transmitted.
    """
    def __init__(self):
        self.keys_file = os.path.join(Config.DATA_DIR, 'api_keys.enc')
        self.cipher = self._get_or_create_cipher()
    
    def _get_or_create_cipher(self):
        """Get or create encryption key from local file."""
        key_file = os.path.join(Config.DATA_DIR, '.encryption_key')
        
        if os.path.exists(key_file):
            with open(key_file, 'rb') as f:
                key = f.read()
        else:
            key = Fernet.generate_key()
            os.makedirs(Config.DATA_DIR, exist_ok=True)
            with open(key_file, 'wb') as f:
                f.write(key)
        
        return Fernet(key)
    
    def store_key(self, service: str, key_name: str, key_value: str):
        """Store an encrypted API key."""
        keys = self._load_keys()
        if service not in keys:
            keys[service] = {}
        
        encrypted_value = self.cipher.encrypt(key_value.encode()).decode()
        keys[service][key_name] = encrypted_value
        self._save_keys(keys)
    
    def get_key(self, service: str, key_name: str) -> str | None:
        """Retrieve and decrypt an API key."""
        keys = self._load_keys()
        if service in keys and key_name in keys[service]:
            encrypted_value = keys[service][key_name]
            return self.cipher.decrypt(encrypted_value.encode()).decode()
        return None
    
    def list_services(self) -> list[str]:
        """List all services with stored keys."""
        keys = self._load_keys()
        return list(keys.keys())
    
    def delete_key(self, service: str, key_name: str):
        """Delete a specific API key."""
        keys = self._load_keys()
        if service in keys and key_name in keys[service]:
            del keys[service][key_name]
            # Clean up empty services
            if not keys[service]:
                del keys[service]
            self._save_keys(keys)
    
    def _load_keys(self) -> dict:
        """Load encrypted keys from file."""
        if os.path.exists(self.keys_file):
            with open(self.keys_file, 'r') as f:
                return json.load(f)
        return {}
    
    def _save_keys(self, keys: dict):
        """Save encrypted keys to file."""
        os.makedirs(Config.DATA_DIR, exist_ok=True)
        with open(self.keys_file, 'w') as f:
            json.dump(keys, f, indent=2)

# Global instance
key_manager = SecureKeyManager()