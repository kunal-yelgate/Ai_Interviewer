from abc import ABC, abstractmethod


class AvatarProvider(ABC):
    @abstractmethod
    def create_session(self, consent: bool) -> dict:
        raise NotImplementedError
