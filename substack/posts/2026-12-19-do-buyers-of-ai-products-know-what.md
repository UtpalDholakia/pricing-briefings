---
title: "Do Buyers of AI Products Know What They Are Paying For? A Study of Metered AI as a Credence Good"
subtitle: "I gave four AI models the same 16 pricing problems. While all four solved every problem correctly, their costs varied considerably with little insight into the reason behind the differences."
date: "2026-12-19"
slug: "do-buyers-of-ai-products-know-what"
url: "https://thepricingconundrum.substack.com/p/do-buyers-of-ai-products-know-what"
audience: "free"
post_id: null
word_count: 4963
full_text: true
imported_from: "feed"
---

\[Embedded social post not preserved in the export\]

##### ***Summary.*** In four previous posts, I studied how AI shopping agents respond to prices when making buying decisions. In these experiments, I was also a buyer, paying the AI companies for each response I got from their models. One oft-cited advantage of usage-based pricing is that you only pay for what you use. But in the case of AI, who decides how much you use? In this post, I report the results of a study in which I gave four AI models the same 16 pricing problems to solve. Across 4,720 trials, the models provided the correct response every time. OpenAI’s GPT-6 Sol and Anthropic’s Claude Sonnet 5.5 had identical prices for input and output tokens. Yet, at their default settings, it cost me 79% more to have Claude solve my pricing problems relative to GPT-6 Sol. Furthermore, I paid Google 4.5X to have Gemini 3.8 Flash solve the problems at its high reasoning effort setting compared to its low setting. Did I need all this additional thinking? I discuss why metered AI has the characteristics of what economists call a credence good and its implications for buyers and sellers of AI.

![](https://substackcdn.com/image/fetch/$s_!piZ3!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcf37e226-36ce-49c3-9478-57a730831521_1478x1064.png)

##### 

“Let there be one measure of wine throughout our whole realm; and one measure of ale; and one measure of corn...; of weights also let it be as of measures.” – [Magna Carta, clause 35](https://medieval.ucdavis.edu/20B/carta.html) (1215)

### **Introduction**

In the [first post](https://thepricingconundrum.substack.com/p/are-behavioral-pricing-tactics-dying) in my series on AI shopping agents, I described an experiment in which a product was listed for \$70 with free shipping. Tucked away in the last line of the product description was a \$12 handling fee. Would the AI shopping agent pick up on this fee, add it to the \$70 list price, and choose the competing product priced at \$80? In 199 of 200 trials in that experiment, the AI shopping agent chose the \$80 product.

In the [second post](https://thepricingconundrum.substack.com/p/how-much-is-a-machine-buyer-willing), I studied how much more an AI shopping agent would pay for a better product. In the [third](https://thepricingconundrum.substack.com/p/can-a-lesser-known-retailer-win-over) and [fourth](https://thepricingconundrum.substack.com/p/when-does-an-ai-shopping-agent-find) posts, I was interested in whether a lesser-known retailer could get an AI shopping agent to consider buying from it by offering a lower price. As readers of these posts know, I didn’t actually buy a single blender, but I did have to pay the AI companies to do all this shopping for me. The total price tag across the experiments in those four posts was several hundred dollars.

Consider the following example from the study I’ll describe in this post. I asked Google’s Gemini 3.8 Flash to calculate the total amount of an invoice for 3 units of an item priced at \$12.50 apiece, 2 units of a second item at \$7.25 apiece, and 1 unit of a third item at \$30. I asked Gemini to end its response with “FINAL:” followed by the answer so I could grade it automatically. I gave it the exact same problem 25 times. In 20 of the 25 trials, its entire response was: “FINAL: 82.” (In the remaining 5 trials, Gemini was a little more verbose.)

How much did I pay Google for this calculation? Approximately 7/100 of a cent. Even for someone who writes a newsletter on pricing strategies and pays attention to prices, ruminating over seven hundredths of a cent may seem a bit strange. But it’s worth considering exactly what I paid for.

### **The Per-Token Pricing Model**

When you use an AI model through the provider’s developer interface (or API), as I did in these studies, you’re typically charged separately for what you send it (the input) and what it generates in response (the output). Both are measured in tokens, and a token can be a word, part of a word, a number, a punctuation mark, and so on.

For instance, at the time I conducted this study (in mid-October 2026), Google charged [\$0.75 per million input tokens and \$3.75 per million output tokens](https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/) for Gemini 3.8 Flash. How many output tokens do you think I paid for in the 20 trials in which Gemini gave me the identical nine-character response?

The median for the 20 trials was 166 output tokens. Of these, approximately 5 tokens accounted for the answer I received. The remaining 161 or so tokens (or 97% of the output tokens I paid for) were used by Gemini to “think” about how to solve my invoice problem. Google told me how many of these reasoning tokens it used, although I couldn’t see the reasoning itself. I’ll refer to these reasoning tokens as hidden tokens. Incidentally, as [OpenAI explains](https://developers.openai.com/api/docs/guides/reasoning), it is possible for an AI model to use up its entire output allowance reasoning about your question without providing you with an answer.

For some AI models, the customer can [specify how much reasoning effort](https://developers.openai.com/api/docs/models/gpt-6-sol) the model should use, e.g., low, medium, or high. If I don’t specify an effort level, the AI company chooses one for me. Either way, how many tokens the model will end up using to solve my particular problem is pretty much up to the model, and something that I have little control over.

Consequently, I knew exactly how much Google charged per million tokens, and it told me how many tokens I’d used down to the last token. How was I to know how many I needed? This is the pricing conundrum I want to explore in this post.

### **Metered AI as a Credence Good**

If I take my car to a mechanic because the brakes are squeaking, and the mechanic replaces the brake pads and the rotors, I’ll know soon enough whether the brakes are still squeaking. But there’s no way for me to know whether replacing the rotors was necessary, or if simply replacing the brake pads would have taken care of the problem. For most lay people, car repair is a classic example of a credence good.

The concept of credence qualities was introduced in a [classic 1973 paper](https://doi.org/10.1086/466756) that extended the distinction between search and experience qualities of a product as well. I can find out how much the mechanic charges per hour for labor before I agree to have my car repaired (a search quality), and I’ll find out soon enough whether my brakes have stopped squeaking after I pick up my car (an experience quality). But whether I needed new rotors is a credence quality. I may be none the wiser even after driving my car for several years.

A [review of research on credence goods](https://ideas.repec.org/a/aea/jeclit/v44y2006i1p5-42.html) describes three things that can go wrong when I take my car to the mechanic. If the mechanic replaces the rotors unnecessarily, I’ve been overtreated. If the rotors also need replacing and the mechanic only replaces the brake pads, I’ve been undertreated. And if the mechanic charges me for new rotors and leaves the old ones in place, I’ve been overcharged. What is particularly interesting about the AI example is that I knew the answer to my invoice problem before I asked Gemini the question. And yet, I have no idea whether Gemini needed to do all that thinking to come up with \$82.

There’s already some research on [algorithmic advice as a credence good](https://www.zew.de/en/publications/algorithmic-advice-as-a-credence-good). In one experiment, 1,263 participants were asked to estimate the number of dots in an image, assisted by an algorithm that systematically underestimated the number of dots. Even after repeated trials, participants had difficulty assessing the quality of the algorithm’s advice. Interestingly, explaining how the algorithm worked helped participants recognize its bias but actually made their estimates less accurate. Providing them with the correct answer after each round, on the other hand, improved their subsequent estimates.

Other research has examined whether charging by the token gives AI companies [an incentive to misreport usage](https://arxiv.org/abs/2505.21627). For instance, a [recent study](https://arxiv.org/abs/2605.30040) tested three methods of auditing AI usage. In the most permissive condition, it was possible to inflate the number of hidden reasoning tokens by an average of 1,469% without detection. Obviously, this finding tells us little about the extent to which AI companies actually overcharge their customers.

In my study, I took the token counts reported by the AI companies at face value, given my main interest was in understanding the AI pricing from a customer’s perspective. Specifically, I wanted to know how much I would end up paying different AI companies to solve the exact same pricing problems, and how much I could influence what I paid by changing the model’s reasoning effort.

### **Procedure**

I conducted the study in October 2026 using the same four AI models I used in my studies of charm prices and partitioned prices: OpenAI’s GPT-6 Sol, Google’s Gemini 3.8 Flash, Anthropic’s Claude Sonnet 5.5, and Meta’s open-weight Muse Glimmer 30B. I accessed Muse Glimmer through Together AI initially. For each request, I recorded the number of input and output tokens the company reported and estimated how much the request cost me using its posted prices. For the requests I made through OpenRouter, I used the cost it reported.

I wrote the problems myself to reduce the likelihood that the AI models had encountered the exact same problems in their training data. Each had one numerical answer. The simplest problems included the invoice problem discussed earlier and calculating a percentage discount, the medium ones included break-even analysis, and the relatively harder problems involved determining the most profitable price given a production constraint.

In my first pilot study, all four AI models solved every single problem correctly. Consequently, I added four “very hard” problems and conducted a second pilot. This gave me 4 problems at each of 4 difficulty levels. In one of the very hard problems, the AI model had to calculate the maximum profit a seller could earn by offering the same two-part price (i.e., a membership fee and a per-unit price) to two groups of customers. The wrinkle in this problem was that the most profitable thing for the seller to do was to exclude one of the two groups of customers altogether. Table 1 provides the problems included in the study.

[Embedded content: datawrapper.dwcdn.net](https://datawrapper.dwcdn.net/hbpmP/2/)

There were four parts to the main study. First, I gave each of the 16 problems to each of the four AI models 25 times at its default settings (16 × 4 × 25 = 1,600 trials). Second, for the three AI models that allowed me to vary the reasoning effort, I presented each problem 15 times at each of three effort levels (16 × 3 × 15 × 3 = 2,160 trials).

Third, I accessed Muse Glimmer in three different ways: directly through Together AI, through Together AI using OpenRouter, and through DeepInfra using OpenRouter. OpenRouter is a marketplace through which a buyer can access the same AI model from different providers. I specified which of the two providers to use in each case and repeated each problem 20 times (16 × 3 × 20 = 960 trials).

Finally, I was curious about whether a token was the same unit of measurement across AI companies. I sent each model the same six stimuli and compared the input token counts. I used passages in English, Spanish, Hindi, and Chinese, a table of numbers, and a short computer program. I also sent each model a single period in place of the text to find out how many input tokens the instructions and the formatting of the request accounted for. I repeated these seven requests with each of the three older model IDs, resulting in a total of 49 requests. I report the results for the four models I used to solve the pricing problems. All in all, I estimated the cost of the 4,769 requests at \$11.25. The prompts, code, and data are available on request.

### **Results**

In all 4,720 trials, I didn’t get a single wrong answer. So much for my “very hard” pricing problems! For my present purpose, however, this result is quite useful since it allows me to compare how much I paid for the same correct answers.

#### ***1. Cost per problem across AI models***

Let’s go back to the invoice problem. Table 2 shows how much it cost me to get the \$82 answer from each AI model. Note that the numbers for Gemini are for all 25 trials, including the 5 in which it gave me a longer answer.

[Embedded content: datawrapper.dwcdn.net](https://datawrapper.dwcdn.net/A1BGe/2/)

As table 2 shows, Muse Glimmer used nearly 6 times as many output tokens as GPT-6 Sol (349 vs. 60), but was still the least expensive of the four models. From a customer perspective, irrespective of the intermediate values, the lowest price in the last column is reason enough to use Muse Glimmer.

To facilitate comparisons across the AI models across the mix of pricing problems, I calculated the total cost of all 400 trials for each AI model (16 problems × 25 repetitions) and multiplied it by 2.5. Table 3 provides the results, where the amounts shown are estimates of what I would have paid each AI company to solve 1,000 pricing problems, assuming the same mix of problems of varying difficulty as in my study.

[Embedded content: datawrapper.dwcdn.net](https://datawrapper.dwcdn.net/MSlMQ/2/)

The results showed that GPT-6 Sol, tied with Claude Sonnet for being the most expensive AI model on a per-token basis, turned out to be the least expensive one to use. Gemini’s output tokens were priced at 37.5% of Sol’s, but it used over 4X as many per problem, on average, and cost me 40% more. Muse Glimmer’s output tokens cost only 15% as much as Sol’s, yet I paid approximately 24% more to have Muse Glimmer solve my problems.

To me, the most telling comparison in Table 3 is between GPT-6 Sol and Claude Sonnet. Both charged \$2 per million input tokens and \$10 per million output tokens. Had I relied on their price lists, I would have been indifferent between the two as far as price was concerned. For a million problems in the same proportions as in my study, using the rounded figures in Table 3, I would have paid OpenAI \$1,720 and Anthropic \$3,080, a difference of \$1,360 (or 79%).

The interesting question is the reason behind the difference. Was Claude more expensive because it did more thinking? By my estimate, Claude used an average of 63 reasoning tokens per problem, when compared to Sol’s 95. What I was paying extra for was mainly the length of Claude’s answers. They averaged 447 characters when compared to Sol’s 170.

#### ***2. The cost of additional reasoning***

In this part of the study, I varied the reasoning effort of each AI model at three levels (low, medium, and high) to examine its impact on the cost of solving the pricing problems. I excluded Muse Glimmer from this analysis because its reasoning effort could not be varied in the same way as that of the other three AI models. As shown in Table 4, the most pronounced effect was for Gemini. It cost me 4.5 times as much to get my problems solved at the high effort setting as at the low one. For the two-part pricing problem, at high effort, Gemini used a median of 6,792 output tokens, going as high as 10,949 in one trial.

[Embedded content: datawrapper.dwcdn.net](https://datawrapper.dwcdn.net/DOSfW/1/)

Of greater practical significance to most buyers, I suspect, is the last column of Table 4. What happens if you simply use the model as is? [Google had chosen medium effort](https://ai.google.dev/gemini-api/docs/thinking) for me. In the trials in which I specified the effort, medium cost approximately 75% more than low (\$2.43 vs. \$1.39). For Sol, the corresponding difference was 36%. [Anthropic’s default was high](https://platform.claude.com/docs/en/models/sonnet-5-5/overview), the only setting at which I found evidence of private reasoning by Claude, and that too on only two of my very hard problems.

#### ***3. Different prices for the same request***

Even when I didn’t change a thing, what I paid varied quite a bit from one trial to the next. For instance, in solving one inventory problem, Claude used anywhere from 159 to 755 output tokens. For each problem, I divided the highest amount I paid in the 25 trials at the default setting by the lowest. The median of these 16 ratios was 1.4 for Claude and 2.2 for Gemini.

Recall the 20 trials in which Gemini’s entire answer to my invoice problem was “FINAL: 82.” I sent Google exactly the same request and got back exactly the same answer. Yet, I paid 42% more for the most expensive of these answers than for the least expensive one.

#### ***4. Different number of tokens used for the same input text***

So far, I’ve focused primarily on the variability in the number of output tokens generated by the different AI models. But what about input tokens? You would think that if I sent the exact same text to two AI models that charged the same price per million input tokens, I would pay the same amount to both companies.

To investigate this question, I used six different inputs. Four of them were short passages describing the concept of credence goods in English, Spanish, Hindi, and Chinese, with some variation in their length and content. The remaining two were a Python program for calculating graduated prices and a table containing ten invoice records. I submitted each of these six inputs in exactly the same form to each of the four AI models. To estimate the number of tokens attributable to the text alone, I subtracted the input token count for the request containing just a period and added back one token for the period. Table 5 shows these estimates.

[Embedded content: datawrapper.dwcdn.net](https://datawrapper.dwcdn.net/mTvxa/3/)

Consider the 161-word English passage. Anthropic reported 292 input tokens for the entire request, and OpenAI reported 201. Of these, I estimated that the passage itself accounted for 273 and 184 tokens, respectively. Recall that the two companies charged the same price per million input tokens. Thus, for the passage alone, I estimated that I paid Anthropic 48% more than I paid OpenAI to read the very same paragraph! For the Spanish passage, I paid 82% more, and for the Hindi passage, 2.3 times as much. Interestingly, by my estimate, the table of invoice records took 54% more input tokens with Gemini than with Sol.

The reason for these discrepancies is that AI companies use [different tokenizers](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them), i.e., the software that divides text into tokens. Consequently, a token is not a standardized unit of measurement across AI companies. It’s as if two grocery stores quoted me the same price per bag of rice and left it up to me to figure out how much rice each one had put in its bag.

#### ***5. The cost of buying the same AI model from different providers***

So far, I’ve compared the costs of using different AI models. But what happens when I purchase the services of the exact same AI model from different sellers? As I discussed earlier, Meta’s Muse Glimmer is an open-weight model, meaning that different companies can host it and sell access to it at prices of their choosing.

I purchased access to Muse Glimmer in three different ways, directly from Together AI, from Together AI through the [OpenRouter marketplace](https://openrouter.ai/meta/muse-glimmer-30b), and from DeepInfra through OpenRouter. In each case, I gave Muse Glimmer the same 16 pricing problems to solve 20 times apiece, for a total of 960 trials.

Interestingly, the average number of output tokens used per pricing problem was remarkably consistent across the three purchase arrangements, ranging from 1,350 to 1,379. However, the estimated cost of solving 1,000 pricing problems was \$2.11 when I purchased directly from Together AI, \$2.05 when I purchased from Together AI through OpenRouter, and \$1.66 when I purchased from DeepInfra through OpenRouter. Thus, I could save approximately 20% simply by changing the provider of the very same AI model, without sacrificing accuracy.

Recall that when comparing different AI models, the one with the lowest posted token prices turned out to be more expensive to use than GPT-6 Sol, which tied with Claude for the highest posted prices. When buying the same AI model from different sellers, however, going by the posted token prices worked quite well, at least in the case of Muse Glimmer.

### **Assessing Overtreatment**

In the context of metered AI, overtreatment occurs when the AI model uses more billable tokens than are necessary to solve the customer’s problem reliably. This is analogous to the mechanic replacing my car’s rotors when replacing the brake pads alone would have taken care of the squeaking. Based on Table 4, it’s tempting to conclude that I was overtreated when I used Gemini’s default setting. Had I bothered to change the setting to low, I could have gotten every problem solved correctly and saved quite a bit of money (relatively speaking).

There’s an important limitation of my study that bears directly on this conclusion. Despite the impressive-sounding number of 4,720 trials, I only had 16 distinct pricing problems. Having an AI model solve my two-part pricing problem correctly for the nth time tells me precious little about how it will do on a 17th problem that I haven’t given it before.

Could Gemini have added up my invoice reliably with the 60 output tokens Sol used? I can’t tell from my study. Even at the low effort setting, Gemini used at least 103 output tokens in each of the 15 trials. Even a perfect audit of Google’s bill would tell me how many tokens Gemini generated, but it wouldn’t tell me the efficiency with which they were used.

### **Price Structures and Seller Incentives**

As I’ve argued in previous posts in The Pricing Conundrum, [every price structure has its own vulnerability](https://thepricingconundrum.substack.com/p/why-every-pricing-structure-is-vulnerable). Consider what happens if, instead of paying Google by the token, I pay a flat monthly subscription fee to use Gemini. How much additional revenue will Google earn from me if Gemini uses 10,949 tokens to solve my two-part pricing problem instead of, say, 1,000? Zero. And it will incur the additional cost of generating the 9,949 tokens. Now, as a subscriber, I ought to be concerned about precisely the opposite problem, i.e., whether Gemini is thinking enough about my pricing problem before giving me an answer.

[Embedded content: datawrapper.dwcdn.net](https://datawrapper.dwcdn.net/lWmMk/2/)

How much do customers care about the default? On March 4, 2026, [Anthropic](https://www.anthropic.com/research/april-23-postmortem) lowered Claude Code’s default reasoning effort from high to medium because some customers had to wait so long for a response that they thought the application had frozen. It changed the default back to high on April 7. Customers preferred to have Claude do more thinking as a matter of course and to decide for themselves when they wanted it to think less. (Anthropic attributed the change to response time, and its API was unaffected.)

What if the AI company charges me [a fixed amount for each invoice it processes](https://thepricingconundrum.substack.com/p/outcome-based-pricing-in-practice)? I’ll know exactly how much I’ll have to pay to process 1,000 invoices. But what happens if it can’t decipher the handwriting on 50 of them? Or, worse still, what if it misreads a handwritten 7 as a 1, adds up the numbers correctly, and sends the invoice on for payment?

### **The Limits of Price Transparency**

An [August 2026 piece](https://a16z.com/you-are-not-a-model-dont-price-per-token/) makes a persuasive case for charging customers for units of work that are meaningful to them and suggests using credits to do so. As I’ve discussed in an [earlier post on credit-based pricing](https://thepricingconundrum.substack.com/p/the-double-conversion-problem-in), the issue here is how much work a credit buys. If I pay \$100 for 1,000 credits and the company increases the number of credits it takes to process an invoice from 1 to 2, it has doubled my price. How many of us would notice this price increase as readily as we would an increase in the price of the 1,000 credits from \$100 to \$200?

With token pricing, I can use a [token counter](https://developers.openai.com/api/docs/guides/token-counting) to check the number of tokens in my request. One [proposal](https://arxiv.org/abs/2505.21627) is to price each token in proportion to the number of characters in it. This would certainly simplify my price comparison for the 161-word paragraph.

What about showing me all the work the AI model did on my behalf? In a [series of experiments](https://doi.org/10.1287/mnsc.1110.1376), customers sometimes valued a service more when they had to wait for it and could see the work being done on their behalf than when they received the same service instantaneously. This phenomenon is called the “labor illusion.” I wonder to what extent those of us who watch an AI model “thinking” are susceptible to the labor illusion. Had Google shown me all the arithmetic it did to arrive at \$82, would I have been more inclined to believe that all of it was necessary?

### **Practical Implications for AI Buyers and Pricing Managers**

One of the more useful findings from the research on credence goods, in my opinion, comes from an [experiment involving 936 participants](https://www.aeaweb.org/articles?id=10.1257/aer.101.2.526). Making the seller liable for solving the customer’s problem had a substantial effect on the efficiency of the market. Allowing the customer to verify which treatment the seller had provided had, at best, a minor effect. With this finding and the results of my study in mind, I have four suggestions.

#### ***1. Do your own price comparison.***

One issue that comes up in [research on markets for expert services](https://ideas.repec.org/p/nwu/cmsems/959.html) is how much it costs the customer to shop around and have the same problem diagnosed a second time. One nice thing about buying AI is how inexpensive it can be to do this. I estimated that the AI usage charges for my study at \$11.25 in AI usage charges. I’d take a sample of the work my company actually does, including the cases that give us the most trouble, and have several AI models do it. I’d include what it costs us to check the work and redo it when the model messes up. And I’d repeat the exercise after a model update.

How much does the choice of problems matter? Had I limited my comparison at the default settings to the original 12 problems, Muse Glimmer would have been my least expensive option at \$0.93 per 1,000 problems compared to \$1.03 for Sol. Adding the four very hard problems reversed the ranking.

#### ***2. Find out how much an error costs you.***

From Table 4, the difference between Gemini’s high and low effort settings looks enormous when I tell you that one costs 4.5 times as much as the other. Using the rounded figures in the table, the difference is \$4.86 per 1,000 problems. If using high effort saved me one mistake in solving these 1,000 problems and it cost me \$5 to rectify the mistake, I’d come out ahead. Did I find such a benefit in my study? No. But this is precisely what I’d want to find out before deciding how much reasoning effort to buy.

#### ***3. Specify what constitutes a completed job and who pays when it isn’t completed.***

For instance, [Clay](https://www.clay.com/faq/do-unsuccessful-searches-consume-data-credits-what-about-actions) specifies that when a data enrichment request turns up no data, the customer uses up neither Data Credits nor Actions. I like how specific the company is about what it won’t charge for. In my invoice example, I’d want to know what happens to the 50 illegible invoices and who pays to correct the ones processed incorrectly. For more open-ended work, I’d want an estimate and a dollar limit beyond which the seller has to get my approval to proceed.

#### ***4. Treat a change in the default setting as a potential price change.***

Suppose Google were to change Gemini’s default reasoning effort from medium to high tomorrow, leaving its token prices unchanged. As a pricing manager, would you consider this a price increase? If I continued to use the default for my mix of pricing problems, going by the medium and high effort trials in Table 4, my bill would go up from \$2.43 to \$6.25 per 1,000 problems, an increase of 157%. I, for one, would consider this a whopping price increase. I’d expect Google to tell me about it beforehand, explain what I’d gain from the additional thinking, and make it easy for me to retain my existing setting.

### **Conclusion**

In my first study of AI shopping agents, I was quite impressed by how adept the four models were at figuring out that a product advertised for \$70 with free shipping would actually cost \$82. In the present study, I had no difficulty figuring out that the three line items on my invoice added up to \$82. In fact, I had to know the answer to conduct the study in the first place.

What I still don’t know is how much thinking I needed to buy from Google to get it to tell me something I already knew. How am I going to figure this out when I ask it a question to which I don’t know the answer?
