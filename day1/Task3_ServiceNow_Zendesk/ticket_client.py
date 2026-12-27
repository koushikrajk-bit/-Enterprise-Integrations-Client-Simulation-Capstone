from abc import ABC, abstractmethod


class TicketClient(ABC):

    @abstractmethod
    def create_ticket(self, title, description):
        pass

    @abstractmethod
    def get_ticket(self, ticket_id):
        pass

    @abstractmethod
    def add_comment(self, ticket_id, comment):
        pass
