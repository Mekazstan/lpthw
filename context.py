# Learning to create & use Context Manager
import time
from typing import IO
from types import TracebackType
from typing import Self, Any, Type

class Timer:
    def __init__(self, name: str) -> None:
        self.name = name
        
    def __enter__(self) -> Self:
        self._start_time: float = time.perf_counter()
        print('Time Started!')
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self._end_time: float = time.perf_counter()
        elapsed_time: float = self._end_time - self._start_time
        print(f"Elapsed time: {elapsed_time:.4f}s")
        print(exc_type, exc_tb, exc_val)

class FileManager:
    
    def __init__(self, filename: str, mode: str) -> None:
        self.filename = filename
        self.mode = mode
        
    def __enter__(self) -> IO:
        self._file = open(self.filename, self.mode)
        print(f"Custom opening of file: {self.filename}")
        return self._file
    
    def __exit__(self, exc_type, exc_tb, exc_val) -> None:
        if self._file:
            self._file.close()
            print(f"Custom closing of: {self.filename}")
            
def main() -> None:
    with Timer('for..loop timer') as timer:
        print(timer.name)
        for _ in range(100_000_000):
            pass
        
    with FileManager("new_file.txt", "r") as file:
        data: str = file.read()
        print(data)
        
if __name__ == "__main__":
    main()