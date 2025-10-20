from pathlib import Path
from .command import GitCommand


class Repo(object):
    """
    Abstraction of a Git repository (i.e. the MkDocs project).
    """

    def __init__(self):
        """TODO: Implement this function"""
        self._authors = {}  # indexed by email
        self._commits = {}  # indexed by SHA
        self._pages = {}    # indexed by path
        self._config = {}
        self._total_lines = 0

    def add_total_lines(self, cnt: int=1):
        """
        Add line(s) to the number of total lines in the repository.

        Args:
            number of lines to add, default: 1
        """
        """TODO: Implement this function"""
        self._total_lines += cnt

    def author(self, name, email: str):
        """Return an Author object identified by name and email.

        Note: authors are indexed by their email only.
        If no Author object has yet been registered
        a new one is created using name and email.

        Args:
            name: author's full name
            email: author's email address.

        Returns:
            Author object
        """
        """TODO: Implement this function"""
        if email not in self._authors:
            # Create a simple Author-like object since Author class is not defined
            author_obj = type('Author', (), {
                'name': name,
                'email': email,
                'contributions': 0
            })()
            self._authors[email] = author_obj
        return self._authors[email]

    def get_authors(self):
        """
        Sorted list of authors in the repository.

        Default sort order is by ascending names, which can be changed
        to descending and/or by contribution

        Args:

        Returns:
            List of Author objects
        """
        """TODO: Implement this function"""
        authors = list(self._authors.values())
        return sorted(authors, key=self._sort_key)

    def config(self, key: str=''):
        """
        Return the plugin configuration dictionary or a single config value.

        Args:
            key: lookup key or an empty string.
        """
        """TODO: Implement this function"""
        if key == '':
            return self._config
        return self._config.get(key)

    def find_repo_root(self):
        """
        Determine the root directory of the Git repository,
        in case the current working directory is different from that.

        Raises a GitCommandError if we're not in a Git repository
        (or Git is not installed).

        Args:

        Returns:
            path as a string
        """
        """TODO: Implement this function"""
        git_cmd = GitCommand()
        result = git_cmd.run(['rev-parse', '--show-toplevel'])
        return result.strip()

    def get_commit(self, sha: str, **kwargs):
        """
        Return the (cached) Commit object for given sha.

        Implicitly creates a new Commit object upon first request,
        which will trigger the git show processing.

        Args:
            40-byte SHA string

        Returns:
            Commit object
        """
        """TODO: Implement this function"""
        if sha not in self._commits:
            # Create a simple Commit-like object since Commit class is not defined
            commit_obj = type('Commit', (), {
                'sha': sha,
                'repo': self
            })()
            self._commits[sha] = commit_obj
        return self._commits[sha]

    def page(self, path):
        """
        Return the (cached) Page object for given path.

        Implicitly creates a new Page object upon first request,
        which will trigger the git blame processing.

        Args:
            path: path (str or Path) to the page's markdown source.

        Returns:
            Page object
        """
        """TODO: Implement this function"""
        path_str = str(path)
        if path_str not in self._pages:
            # Create a simple Page-like object since Page class is not defined
            page_obj = type('Page', (), {
                'path': path_str,
                'repo': self
            })()
            self._pages[path_str] = page_obj
        return self._pages[path_str]

    def set_config(self, plugin_config):
        """
        Store the plugin configuration in the Repo instance.

        Args:
            - plugin_config: dictionary
        """
        """TODO: Implement this function"""
        self._config = plugin_config

    def _sort_key(self, author):
        """
        Return a sort key for an author.

        Args:
            author: an Author object

        Returns:
            comparison key for the sorted() function,
            determined by the 'sort_authors_by' configuration option
        """
        """TODO: Implement this function"""
        sort_by = self._config.get('sort_authors_by', 'name')
        reverse = self._config.get('sort_authors_reverse', False)
        
        if sort_by == 'contribution':
            key = getattr(author, 'contributions', 0)
        else:  # default to 'name'
            key = getattr(author, 'name', '')
        
        # If reverse is True, negate numeric values or reverse strings
        if reverse:
            if isinstance(key, (int, float)):
                key = -key
            elif isinstance(key, str):
                key = key[::-1]
        
        return key

    def total_lines(self):
        """
        The total number of lines in the project's markdown files
        (as counted through git blame).

        Args:

        Returns:
            int total number of lines in the project's markdown files
        """
        """TODO: Implement this function"""
        return self._total_lines


class AbstractRepoObject(object):
    """
    Base class for objects that live with a repository context.
    """

    def __init__(self, repo: Repo):
        self._repo = repo

    def repo(self):
        """
        Return a reference to the Repo object.

        Args:

        Returns:
            Repo instance
        """
        return self._repo
