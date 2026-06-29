import math


class Pagination:

    @staticmethod
    def paginate(
        query,
        page: int,
        limit: int,
    ):

        total_records = query.count()

        total_pages = math.ceil(total_records / limit) if limit else 1

        data = (
            query
            .offset((page - 1) * limit)
            .limit(limit)
            .all()
        )

        return {
            "page": page,
            "limit": limit,
            "total_records": total_records,
            "total_pages": total_pages,
            "data": data,
        }