"""
add decorators whenever neccessary for testing and comments
"""

class Event(object):

    """
    Event is the base class that provides an interface for all subsequent (inherited) events,
    that will trigger further events in the trading infrastructure.
    """
    def  __init__(self):

        """
        contains shared base logic that may be added later
        """
        pass


class MarketEvent(Event):

    def __init__(self):

        """
        Initializes the market event.
        """

        super().__init__()
        self.type = 'MARKET'

class SignalEvent(Event):

    """
    Handles the event of sending a Signal from a strategy object.
    This is recieved by a portfolio object and acted on.
    """

    def __init__(self, symbol, datetime, signal_type):

        """
        Initializes the SignalEvent.

        Parameters:
        - symbol: ticker symbol e.g 'AAPL'
        - datetime: The timestamp at which the signal was generated.
        - signal_type: 'LONG' or 'SHORT'.
        """

        super().__init__()
        self.type = 'SIGNAL'
        self.symbol = symbol
        self.datetime = datetime
        self.signal_type = signal_type

class OrderEvent(Event):

    """
    Handles the event of sending an Order to an execution system.
    The order contains a symbol (e.g 'GOOG'), a type ('Market' or 'limit'),
    quantity and a direction.
    """

    def __init__(self, symbol, order_type, quantity, direction):

        """
        Initializes the order type, setting whether it's a market order ('MKT') or
        limit order ('LMT'), has a quantity (integer) and its direction ('BUY' or 'SELL').

        Parameters:
        - symbol: the instrument to trade.
        - order_type: 'MKT' or 'LMT' for market or limit
        - quantity: non-negative integer for quantity.
        - direction: 'BUY' or 'SELL' for long or short.
        """

        super().__init__()
        self.type = 'ORDER'
        self.symbol = symbol
        self.order_type = order_type
        self.quantity = quantity
        self.direction = direction

    def print_order(self):

        """
        Outputs the values within the order
        """
        print(f"Order: Symbol={self.symbol}, Type={self.order_type}, Quantity={self.quantity}, Direction={self.direction}")

class FillEvent(Event):

    """
    Encapsulates the notion of a Filled Order, as returned from a brokerage.
    Stores the quantity of an instrument actually filled and at what price.
    Furthermore, stores the commission of the trade from the brokerage.
    """

    def __init__(self, time_index, symbol, exchange, quantity, direction, fill_cost, commission=None):

        """
        Initializes the FillEvent object. Sets the symbol, exchange,
        quantity, direction, cost of fill and an optional commission.

        If commission is not provided, the Fill object will 
        calculate it based on the trade size and broker fees.

        Parameters:
        - time_index - The bar-resolution when the order was filled.
        - symbol - The instrument which was filled.
        - exchange - The exchange where the order was filled.
        - quantity - The filled quantity.
        - direction - The direction of fill ('BUY' or 'SELL')
        - fill_cost - The holdings value in dollars.
        - commission - An optional commission sent from the chosen broker.
        """

        super().__init__()
        self.type = 'FILL'
        self.timeindex = time_index
        self.symbol = symbol
        self.exchange = exchange
        self.quantity = quantity
        self.direction = direction
        self.fill_cost = fill_cost

        # calculate commission
        if commission is None:
            self.commission = self.calculate_commission()
        else:
            self.commission = commission




    def calculate_commission(self):

        """
        Calculates the trading fees based on the broker.
        Implement for specific broker
        """

        return
    
