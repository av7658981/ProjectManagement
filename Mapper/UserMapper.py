from Models.User import User
from DTOs.ModelIn import UserIn
from DTOs.ModelOut import UserOut


def to_model(dto: UserIn) -> User:
    return User( **dto.model_dump())


def to_out(model: User) -> UserOut:
    return UserOut.model_validate(model)


def to_out_list(models: list[User]) -> list[UserOut]:
    return [to_out(m) for m in models]
