class Location:
    def __init__(self, rack: str):
        if not isinstance(rack, str) or not rack.strip():
            raise ValueError("Rack location cannot be empty.")
        self.rack = rack.strip()

    def __str__(self) -> str:
        return self.rack