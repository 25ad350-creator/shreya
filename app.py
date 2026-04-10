from flask import Flask, render_template, request # type: ignore
import random

app = Flask(__name__)

# Your motivational messages function
def quotes():
    quote=[' Life is about making an impact, not making an income. --Kevin Kruse','Whatever the mind of man can conceive and believe, it can achieve. –Napoleon Hill','Maybe the whole point was just this?To travel and live life!','Strive not to be a success, but rather to be of value. –Albert Einstein',' Two roads diverged in a wood, and I—I took the one less traveled by, And that has made all the difference.  –Robert Frost',' We become what we think about. –Earl Nightingale','Twenty years from now you will be more disappointed by the things that you didn’t do than by the ones you did do, so throw off the bowlines, sail away from safe harbor, catch the trade winds in your sails.  Explore, Dream, Discover. –Mark Twain','Life is 10% what happens to me and 90% of how I react to it. –Charles Swindoll','The mind is everything. What you think you become.  –Buddha',' Your time is limited, so don’t waste it living someone else’s life. –Steve Jobs',' Either you run the day, or the day runs you. –Jim Rohn','If you hear a voice within you say “you cannot paint,” then by all means paint and that voice will be silenced. –Vincent Van Gogh',' Everything has beauty, but not everyone can see. –Confucius',' Happiness is not something readymade.  It comes from your own actions. –Dalai Lama',' You can’t fall if you don’t climb.  But there’s no joy in living your whole life on the ground. –Unknown',' If you want to lift yourself up, lift up someone else. –Booker T. Washington','I didn’t fail the test. I just found 100 ways to do it wrong. –Benjamin Franklin',"Girls you've gotta know when it's time to turn the page.","If it doesn't agree with your spirit let it go."]
    s=random.choices(quote)
    print("your quote for the day is:",*s)
quotes()


@app.route("/", methods=["GET", "POST"])
def home():
    message = ""
    if request.method == "POST":
        message = quotes()
    return render_template("index.html", bot_message=message)

if __name__ == "__main__":
    app.run(debug=True)
