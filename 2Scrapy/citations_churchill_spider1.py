from pymongo import response
import scrapy

class ChurchillQuotesSpider(scrapy.Spider):
    name = "citations de Churchill"
    start_urls = ["http://evene.lefigaro.fr/citations/winston-churchill",]

    def parse(self, response):
        for cit in response.xpath('//blockquote[@class="fig-quote__content"]'):
            text_value = cit.xpath('.//a[@class="fig-link"]/text()').get()
            author_value = cit.xpath(
                'following-sibling::p[@class="fig-credit"]//a[contains(@class, "fig-credit__author")]/text()'
            ).get()
            yield {"text": text_value.strip(),
                "author": author_value.strip(),
            }