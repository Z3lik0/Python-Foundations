from abc import abstractmethod, ABC

class TableSerializer(ABC):
    def to_string(table:list):
        pass

    @abstractmethod
    def _get_delimiter():
        pass

    @abstractmethod
    def _frmt_str(value:str):
        pass

    @abstractmethod
    def _frmt_int(integer:int):
        pass

    @abstractmethod
    def _frmt_float(value:float):
        pass

class CsvSerializer(TableSerializer):
    def __init__(self, table):
        self.table = table

    def _get_delimiter(self):
        return ','

    def _frmt_str(self, value: str):
        return str(value)
    
    def _frmt_float(self, value: float):
        formatted = f"{value:.2f}"
        return float(formatted)
    
    def _frmt_int(self, integer: int):
        return int(integer)
