from django.conf import settings
from catalog_app.models import ProductBatch


class Basket:
    def __init__(self, request):
        self.session = request.session
        basket = self.session.get(settings.BASKET_SESSION_ID)
        if not basket:
            basket = self.session[settings.BASKET_SESSION_ID] = {}
        self.basket = basket

    def __iter__(self):
        batch_ids = self.basket.keys()
        batch_list = ProductBatch.objects.filter(pk__in=batch_ids).select_related(
            'product', 'size', 'grade', 'provider'
        )
        basket = self.basket.copy()
        for batch in batch_list:
            basket[str(batch.pk)]['product_batch'] = batch
        for item in basket.values():
            item['total_price'] = float(item['price']) * int(item['count'])
            yield item

    def __len__(self):
        return sum(int(item['count']) for item in self.basket.values())

    def save(self):
        self.session[settings.BASKET_SESSION_ID] = self.basket
        self.session.modified = True

    def add(self, product_batch, count=1, update_count=False):
        batch_id = str(product_batch.id)
        if batch_id not in self.basket:
            self.basket[batch_id] = {
                'count': 0,
                'price': str(product_batch.price_per_unit),
            }
        if update_count:
            self.basket[batch_id]['count'] = count
        else:
            self.basket[batch_id]['count'] += count
        self.save()

    def remove(self, product_batch):
        batch_id = str(product_batch.id)
        if batch_id in self.basket:
            del self.basket[batch_id]
            self.save()

    def get_total_price(self):
        return sum(
            float(item['price']) * int(item['count'])
            for item in self.basket.values()
        )

    def clear(self):
        del self.session[settings.BASKET_SESSION_ID]
        self.session.modified = True