from pydantic import BaseModel
from sqlalchemy import delete, insert, select, update


class BaseRepository:
    model: type
    schema: BaseModel = None #type:ignore

    def __init__(self, session):
        self.session = session

    async def get_all(self, *args, **kwargs):
        query = select(self.model)
        result = await self.session.execute(query)
        return [self.schema.model_validate(hotel) for hotel in result.scalars().all()]
        
    async def get_one_or_none(self,**filters_by):
        query = select(self.model).filter_by(**filters_by)
        result = await self.session.execute(query)
        model = result.scalar_one_or_none()
        if model is None:
            return None
        
        return self.schema.model_validate(model)

    async def add(self, hotel_data: BaseModel):
        add_hotel_stmt = (insert(self.model)
        .values(**hotel_data.model_dump())
        .returning(self.model))
        # print(add_hotel_stmt.compile(compile_kwargs={'literal_binds':True}))
        result = await self.session.execute(add_hotel_stmt)
        model = result.scalar_one()
        return self.schema.model_validate(model)

    async def edit(self, data: BaseModel,exclude_unset: bool = False,**filter_by) -> None:
       update_stmt = (update(self.model)
       .filter_by(**filter_by)
       .values(**data.model_dump(exclude_unset=exclude_unset)))
       await self.session.execute(update_stmt)

    async def delete(self,**filters_by) -> None:
        delete_stmt = delete(self.model).filter_by(**filters_by)#type:ignore
        await self.session.execute(delete_stmt)
