T = TypeVar("T")
U = TypeVar("U")

@dataclass(frozen=True) 
class OptionalBox(Generic[T]):
    value: Optional[T]

    def map(self, transform: Callable[[T], U]) -> "OptionalBox[U]":
        return OptionalBox(None if self.value is None else transform(self.value))
