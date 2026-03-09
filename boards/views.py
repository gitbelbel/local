from django.shortcuts import  render, get_object_or_404
from django.shortcuts import redirect

from boards.forms import NewTopicForm, NewBoardForm, NewPostForm
from boards.models import Board, Topic, Post
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.utils.decorators import method_decorator
from django.views.generic import UpdateView
from django.utils import timezone


# Create your views here.
def boards(request):
    boards = Board.objects.all()
    return render(request,'boards/boards.html', {'boards':boards})


# NOUVELLE DISCUSSION
#@login_required
def new_board(request):
    #board = get_object_or_404(Board,pk=board_id)
    # user = User.objects.first()
    if request.method == "POST":
        form = NewBoardForm(request.POST)
        if form.is_valid():
            board = form.save(commit=False)
            #topic.created_by = request.user
            board.save()
            return redirect('boards')
    else:
        form = NewBoardForm()
    return render(request,'boards/new_board.html', {'form':form})


# NOUVEAU SUJET
def board_topics(request, board_id):
    # try:
    #     board = Board.objects.get(pk=board_id)
    # except Board.DoesNotExist:
    #     raise Http404
    board = get_object_or_404(Board, pk = board_id)
    #topic_id = board.topics.id
    topics = board.topics.annotate(comments = Count('posts'))
    #nb_posts = Post.objects.aggregate(codeagence=Max('codeagence'))['codeagence'] + 1
    topics = board.topics.order_by('-created_dt').annotate(comments = Count('posts'))
    return render(request,'boards/topics.html',{'board': board, 'topics': topics})


def topic_posts(request, board_id, topic_id):
    topic = get_object_or_404(Topic,board__pk=board_id, pk= topic_id)
    return render(request, 'boards/topic_posts.html', {'topic': topic})

    def __str__(self):
        return self.subject


@login_required
def new_topic(request,board_id):
    board = get_object_or_404(Board, pk=board_id)
    # user = User.objects.first()
    if request.method == "POST":
        form = NewTopicForm(request.POST)
        if form.is_valid():
            topic = form.save(commit=False)
            topic.board = board
            topic.created_by = request.user
            topic.save()

            post = Post.objects.create(
                message=form.cleaned_data.get('message'),
                created_by = request.user,
                topic=topic
            )
            return redirect('board_topics',board_id = board.pk)
    else:
        form = NewTopicForm()
    return render(request,'boards/new_topic.html',{'board':board,'form':form})

@method_decorator(login_required,name='dispatch')
class PostUpdateView(UpdateView):
    model = Post
    fields = ('message',)
    template_name = 'boards/edit_post.html'
    pk_url_kwarg = 'post_id'
    context_object_name = 'post'

    def form_valid(self, form):
        post = form.save(commit=False)
        post.updated_by = self.request.user
        post.updated_dt = timezone.now()
        post.save()
        return redirect('topic_posts', board_id = post.topic.board.pk,topic_id = post.topic.pk)


#@login_required
def new_post(request, topic_id):
    topic = get_object_or_404(Topic,pk=topic_id)
    # user = User.objects.first()
    if request.method == "POST":
        form = NewPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.topic = topic
            post.created_by = request.user
            post.save()

            post = Post.objects.create(
                message=form.cleaned_data.get('message'),
                created_by = request.user,
                topic=topic
            )
            #return redirect('topic_posts', topic_id = topic.pk)
            return redirect('topic_posts', board_id = post.topic.board.pk, topic_id = post.topic.pk)
        #, topic_id = topic.pk
    else:
        form = NewPostForm()
    return render(request,'boards/new_post.html', {'topic':topic,'form':form})
