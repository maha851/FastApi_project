from sqlalchemy import func, select

from src.repositories.base import BaseRepository
from src.models.hotels import HotelsOrm
from src.schemas.hotels import Hotel


class HotelsRepository(BaseRepository):
    model = HotelsOrm
    schema = Hotel #type:ignore

    async def get_all( #type:ignore
            self,
            location,
            title,
            limit,
            offset,
    ):
        query = select(HotelsOrm)
        if location:
            query = (query
                .filter(func.lower(HotelsOrm.location)
                .contains(location.strip().lower()))
            )
        if title:
            query = (query
                .filter(func.lower(HotelsOrm.title)
                .contains(title.strip().lower())))
        query = (
            query
            .limit(limit)
            .offset(offset)
        )
        print(query.compile(compile_kwargs={"literal_binds": True}))
        result = await self.session.execute(query)
        
        return [self.schema.model_validate(model,from_attributes=True) for model in result.scalars().all()]

