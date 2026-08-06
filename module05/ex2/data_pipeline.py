from abc import ABC, abstractmethod
import typing


class DataProcessor(ABC):

    def __init__(self) -> None:
        self.lst: list[str] = []
        self.processor: list[typing.Any] = []
        self.i = 0

    @abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        tup = (self.i, self.lst[0])
        self.lst.remove(self.lst[0])
        self.processor.remove(self.processor[0])
        self.i += 1
        return tup


class NumericProcessor(DataProcessor):

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        elif isinstance(data, list):
            for value in data:
                if self.validate(value):
                    continue
                else:
                    return False
            return True
        else:
            return False

    def ingest(self, data: int | float) -> None:
        try:
            if not self.validate(data):
                raise ValueError("Improper numeric data")
            elif isinstance(data, (int, float)):
                self.processor.append(data)
                self.lst.append(str(data))
            elif isinstance(data, list):
                for i in data:
                    self.processor.append(i)
                    self.lst.append(str(i))
        except ValueError as e:
            print(f"Got exception: {e}")


class TextProcessor(DataProcessor):

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, (str)):
            return True
        elif isinstance(data, list):
            for value in data:
                if self.validate(value):
                    continue
                else:
                    return False
            return True
        else:
            return False

    def ingest(self, data: str | list[str]) -> None:
        try:
            if not self.validate(data):
                raise ValueError("Improper text data")
            elif isinstance(data, (str)):
                self.processor.append(data)
                self.lst.append(str(data))
            elif isinstance(data, list):
                for i in data:
                    self.processor.append(i)
                    self.lst.append(str(i))
        except ValueError as e:
            print(f"Got exception: {e}")


class LogProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, dict):
            return all(isinstance(key, str)
                       and isinstance(value, str)
                       for key, value in data.items())
        elif isinstance(data, list):
            for value in data:
                if self.validate(value):
                    continue
                else:
                    return False
            return True
        else:
            return False

    def ingest(self, data: dict[str, str]) -> None:
        try:
            if not self.validate(data):
                raise ValueError("Improper log data")
            elif isinstance(data, (dict)):
                self.processor.append(data)
                self.lst.append(": ".join(data.values()))
            elif isinstance(data, list):
                for i in data:
                    self.processor.append(i)
                    self.lst.append(": ".join(i.values()))
        except ValueError as e:
            print(f"Got exception: {e}")


class ExportPlugin(typing.Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSV:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        string = ""
        for i in range(len(data)):
            string += data[i][1]
            if i < len(data) - 1:
                string += ','
        print(string)


class JSON:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        dct: dict[str, str] = {f"item_{index}": value for index, value in data}
        print(dct)


class DataStream():
    def __init__(self) -> None:
        self.proc: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.proc.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for element in stream:
            processed: bool = True
            for process in self.proc:
                if process.validate(element):
                    process.ingest(element)
                    processed = False
                    break
            if processed:
                print(
                    "DataStream error - Can't process"
                    " element in stream:", element
                    )

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self.proc:
            print("No processor found, no data")
        try:
            for process in self.proc:
                lenght = len(process.processor)
                total = lenght + process.i
                print(
                    f"{process.__class__.__name__}:"
                    f"total {total} items processed, remaining"
                    f" {lenght} on processor"
                    )
        except Exception:
            print("No processor found, no data")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for prc in self.proc:
            rst: list[tuple[int, str]] = []
            for _ in range(nb):
                try:
                    tpl: tuple[int, typing.Any] = prc.output()
                    rst.append(tpl)
                except (ValueError, IndexError):
                    break
            if rst:
                plugin.process_output(rst)


def data_pipeline() -> None:
    print("=== Code Nexus - Data Pipeline ===")
    print("\nInitialize Data Stream...\n")
    ds = DataStream()
    num = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    ds.print_processors_stats()

    print("\nRegistering Numeric Processor\n")

    stream = [
        'Hello world',
        [3.14, -1, 2.71],
        [{'log_level': 'WARNING', 'log_message':
          'Telnet access! Use ssh instead'},
         {'log_level': 'INFO', 'log_message':
          'User wil is connected'}],
        42,
        ['Hi', 'five']
        ]
    print(f"Send first batch of data on stream: {stream}\n")
    ds.register_processor(num)
    ds.register_processor(text)
    ds.register_processor(log)
    ds.process_stream(stream)
    ds.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    ds.output_pipeline(3, CSV())
    print()
    ds.print_processors_stats()

    strm = [
        21,
        ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
        [{'log_level': 'ERROR', 'log_message':
          '500 server crash'},
         {'log_level': 'NOTICE', 'log_message':
          'Certificate expires in 10 days'}],
        [32, 42, 64, 84, 128, 168],
        'World hello'
        ]
    print(f"\nSend another batch of data: {strm}\n")
    ds.process_stream(strm)
    ds.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    ds.output_pipeline(5, JSON())
    print()
    ds.print_processors_stats()


if __name__ == "__main__":
    try:
        data_pipeline()
    except Exception as e:
        print(f"\nError: {e}\n")
