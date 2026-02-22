"""
RustChain Client - Python SDK for RustChain blockchain
"""

import asyncio
import aiohttp
from typing import Optional, Dict, Any, List


class RustChainClient:
    """Client for interacting with RustChain node API."""
    
    def __init__(
        self,
        base_url: str = "https://50.28.86.131",
        verify_ssl: bool = False,
        timeout: int = 30
    ):
        """
        Initialize RustChain client.
        
        Args:
            base_url: Base URL of RustChain node
            verify_ssl: Whether to verify SSL certificates
            timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip("/")
        self.verify_ssl = verify_ssl
        self.timeout = timeout
        self._session: Optional[aiohttp.ClientSession] = None
    
    async def _get(self, endpoint: str) -> Dict[str, Any]:
        """Make GET request to API."""
        url = f"{self.base_url}{endpoint}"
        async with self._session.get(url, ssl=self.verify_ssl) as resp:
            resp.raise_for_status()
            return await resp.json()
    
    async def _post(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Make POST request to API."""
        url = f"{self.base_url}{endpoint}"
        async with self._session.post(url, json=data, ssl=self.verify_ssl) as resp:
            resp.raise_for_status()
            return await resp.json()
    
    async def __aenter__(self):
        """Async context manager entry."""
        self._session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=self.timeout)
        )
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        if self._session:
            await self._session.close()
    
    # ==================== API Methods ====================
    
    async def health(self) -> Dict[str, Any]:
        """Get node health status.
        
        Returns:
            Dict with ok, version, uptime_s, etc.
        """
        return await self._get("/health")
    
    async def get_miners(self) -> List[Dict[str, Any]]:
        """Get list of active miners.
        
        Returns:
            List of miner objects.
        """
        return await self._get("/api/miners")
    
    async def get_balance(self, miner_id: str) -> Dict[str, Any]:
        """Get balance for a miner wallet.
        
        Args:
            miner_id: Miner wallet ID
            
        Returns:
            Dict with balance information.
        """
        return await self._get(f"/wallet/balance?miner_id={miner_id}")
    
    async def get_epoch(self) -> Dict[str, Any]:
        """Get current epoch information.
        
        Returns:
            Dict with epoch details.
        """
        return await self._get("/epoch")
    
    async def check_eligibility(self, miner_id: str) -> Dict[str, Any]:
        """Check lottery eligibility for a miner.
        
        Args:
            miner_id: Miner wallet ID
            
        Returns:
            Dict with eligibility status.
        """
        return await self._get(f"/lottery/eligibility?miner_id={miner_id}")
    
    async def submit_attestation(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Submit hardware attestation.
        
        Args:
            payload: Attestation payload
            
        Returns:
            Dict with submission result.
        """
        return await self._post("/attest/submit", payload)
    
    async def transfer(
        self,
        from_wallet: str,
        to_wallet: str,
        amount: float,
        private_key: str
    ) -> Dict[str, Any]:
        """Transfer RTC between wallets.
        
        Args:
            from_wallet: Source wallet address
            to_wallet: Destination wallet address
            amount: Amount to transfer
            private_key: Private key for signing
            
        Returns:
            Dict with transaction result.
        """
        data = {
            "from": from_wallet,
            "to": to_wallet,
            "amount": amount,
            "private_key": private_key
        }
        return await self._post("/wallet/transfer/signed", data)


# ==================== Sync Wrapper ====================

class SyncRustChainClient(RustChainClient):
    """Synchronous wrapper for RustChain client."""
    
    def health(self) -> Dict[str, Any]:
        """Get node health status (sync)."""
        return asyncio.run(super().health())
    
    def get_miners(self) -> List[Dict[str, Any]]:
        """Get list of active miners (sync)."""
        return asyncio.run(super().get_miners())
    
    def get_balance(self, miner_id: str) -> Dict[str, Any]:
        """Get balance for a miner wallet (sync)."""
        return asyncio.run(super().get_balance(miner_id))
    
    def get_epoch(self) -> Dict[str, Any]:
        """Get current epoch information (sync)."""
        return asyncio.run(super().get_epoch())
    
    def check_eligibility(self, miner_id: str) -> Dict[str, Any]:
        """Check lottery eligibility (sync)."""
        return asyncio.run(super().check_eligibility(miner_id))
    
    def submit_attestation(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Submit attestation (sync)."""
        return asyncio.run(super().submit_attestation(payload))
    
    def transfer(
        self,
        from_wallet: str,
        to_wallet: str,
        amount: float,
        private_key: str
    ) -> Dict[str, Any]:
        """Transfer RTC (sync)."""
        return asyncio.run(super().transfer(from_wallet, to_wallet, amount, private_key))


# Convenience function
def create_client(**kwargs) -> SyncRustChainClient:
    """Create a synchronous RustChain client."""
    return SyncRustChainClient(**kwargs)
