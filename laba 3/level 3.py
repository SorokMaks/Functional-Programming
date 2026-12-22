T = TypeVar("T")
E = TypeVar("E")

@dataclass(frozen=True)
class Success(Generic[T]):
    data: T

@dataclass(frozen=True)
class Failure(Generic[E]):
    message: E

Result = Success[T] | Failure[E] 

def make_result(users: tuple[User, ...]) -> Result[list[User], str]:
    return Success(list(users)) if users else Failure("Пользователи не найдены")

def load_users() -> Result[list[User], str]:
    return make_result((
        User("Олег", 22, "oleg@example.com"),
        User("Полина", 19, "polina@example.com"),
        User("Егор", 24, "egor@example.com"),
    ))
