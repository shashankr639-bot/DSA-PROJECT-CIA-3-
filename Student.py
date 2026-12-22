#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define MAX 100

typedef struct {
    int id;
    char name[50], dept[30];
} Student;

typedef struct {
    int id, total, available;
    char title[50];
} Book;

typedef struct {
    int sid, bid;
} Record;

typedef struct {
    int id, priority;
    char description[100];
} Complaint;

Student s[MAX];
Book b[MAX];
Record borrow[MAX], queue[MAX];
Complaint c[MAX];

int ns = 0, nb = 0, nr = 0, nq = 0, nc = 0;

int student(int id) {
    for (int i = 0; i < ns; i++)
        if (s[i].id == id) return i;
    return -1;
}

int book(int id) {
    for (int i = 0; i < nb; i++)
        if (b[i].id == id) return i;
    return -1;
}

void input(char str[], int size) {
    fgets(str, size, stdin);
    str[strcspn(str, "\n")] = 0;
}

int number() {
    char str[20];
    input(str, sizeof(str));
    return atoi(str);
}

/* STUDENTS */
void addStudent() {
    if (ns == MAX) return;

    printf("ID: ");
    s[ns].id = number();

    if (student(s[ns].id) != -1) {
        printf("ID already exists!\n");
        return;
    }

    printf("Name: ");
    input(s[ns].name, 50);

    printf("Department: ");
    input(s[ns].dept, 30);

    ns++;
}

void displayStudents() {
    for (int i = 0; i < ns; i++)
        printf("%d | %s | %s\n", s[i].id, s[i].name, s[i].dept);
}

void searchStudent() {
    printf("Enter ID: ");
    int i = student(number());

    if (i == -1) printf("Not found!\n");
    else printf("%d | %s | %s\n", s[i].id, s[i].name, s[i].dept);
}

void deleteStudent() {
    printf("Enter ID: ");
    int id = number(), i = student(id);

    if (i == -1) {
        printf("Not found!\n");
        return;
    }

    for (int j = 0; j < nr; j++)
        if (borrow[j].sid == id) {
            printf("Student has an issued book!\n");
            return;
        }

    for (int j = 0; j < nq; j++)
        if (queue[j].sid == id) {
            printf("Student has a reservation!\n");
            return;
        }

    for (; i < ns - 1; i++) s[i] = s[i + 1];
    ns--;
    printf("Student deleted!\n");
}

/* BOOKS */
void addBook() {
    if (nb == MAX) return;

    printf("Book ID: ");
    b[nb].id = number();

    if (book(b[nb].id) != -1) {
        printf("ID already exists!\n");
        return;
    }

    printf("Title: ");
    input(b[nb].title, 50);

    printf("Total copies: ");
    b[nb].total = number();

    if (b[nb].total <= 0) return;

    b[nb].available = b[nb].total;
    nb++;
}

void displayBooks() {
    for (int i = 0; i < nb; i++)
        printf("%d | %s | Total: %d | Available: %d\n",
               b[i].id, b[i].title, b[i].total, b[i].available);
}

void deleteBook() {
    printf("Book ID: ");
    int id = number(), i = book(id);

    if (i == -1 || b[i].available != b[i].total) {
        printf("Cannot delete book!\n");
        return;
    }

    for (int j = 0; j < nq; j++)
        if (queue[j].bid == id) {
            printf("Book has reservations!\n");
            return;
        }

    for (; i < nb - 1; i++) b[i] = b[i + 1];
    nb--;
    printf("Book deleted!\n");
}

/* ISSUE BOOK */
void issueBook() {
    int sid, bid;

    printf("Student ID: ");
    sid = number();
    printf("Book ID: ");
    bid = number();

    int si = student(sid), bi = book(bid);

    if (si == -1 || bi == -1 || nr == MAX) {
        printf("Invalid details!\n");
        return;
    }

    for (int i = 0; i < nr; i++)
        if (borrow[i].sid == sid && borrow[i].bid == bid) {
            printf("Already issued!\n");
            return;
        }

    if (b[bi].available == 0) {
        if (nq < MAX) {
            queue[nq++] = (Record){sid, bid};
            printf("Book unavailable. Reservation added!\n");
        }
        return;
    }

    borrow[nr++] = (Record){sid, bid};
    b[bi].available--;
    printf("Book issued!\n");
}

/* RETURN BOOK */
void returnBook() {
    int sid, bid;

    printf("Student ID: ");
    sid = number();
    printf("Book ID: ");
    bid = number();

    int bi = book(bid), pos = -1;

    for (int i = 0; i < nr; i++)
        if (borrow[i].sid == sid && borrow[i].bid == bid)
            pos = i;

    if (bi == -1 || pos == -1) {
        printf("Record not found!\n");
        return;
    }

    for (int i = pos; i < nr - 1; i++) borrow[i] = borrow[i + 1];
    nr--;
    b[bi].available++;

    printf("Book returned!\n");

    for (int i = 0; i < nq; i++) {
        if (queue[i].bid == bid && student(queue[i].sid) != -1) {
            int exists = 0;

            for (int j = 0; j < nr; j++)
                if (borrow[j].sid == queue[i].sid &&
                    borrow[j].bid == bid) exists = 1;

            if (!exists && nr < MAX) {
                borrow[nr++] = queue[i];
                b[bi].available--;

                printf("Issued to reserved student %d\n", queue[i].sid);

                for (int j = i; j < nq - 1; j++) queue[j] = queue[j + 1];
                nq--;
                break;
            }
        }
    }
}

/* RESERVATIONS */
void displayQueue() {
    for (int i = 0; i < nq; i++)
        printf("Student: %d | Book: %d\n", queue[i].sid, queue[i].bid);
}

void cancelQueue() {
    int sid, bid;

    printf("Student ID: ");
    sid = number();
    printf("Book ID: ");
    bid = number();

    for (int i = 0; i < nq; i++)
        if (queue[i].sid == sid && queue[i].bid == bid) {
            for (int j = i; j < nq - 1; j++) queue[j] = queue[j + 1];
            nq--;
            printf("Reservation cancelled!\n");
            return;
        }

    printf("Reservation not found!\n");
}

/* COMPLAINTS */
void addComplaint() {
    if (nc == MAX) return;

    printf("Complaint ID: ");
    c[nc].id = number();

    printf("Description: ");
    input(c[nc].description, 100);

    printf("Priority (1-Critical, 2-High, 3-Medium, 4-Low): ");
    c[nc].priority = number();

    if (c[nc].priority < 1 || c[nc].priority > 4) {
        printf("Invalid priority!\n");
        return;
    }

    nc++;
    printf("Complaint added!\n");
}

void displayComplaints() {
    for (int i = 0; i < nc; i++)
        printf("%d | %s | Priority: %d\n",
               c[i].id, c[i].description, c[i].priority);
}

/* REPORT */
void report() {
    printf("\nStudents: %d\nBooks: %d\nBorrowings: %d\n",
           ns, nb, nr);
    printf("Reservations: %d\nComplaints: %d\n", nq, nc);
}

/* SAVE DATA */
void save() {
    FILE *f;

    f = fopen("students.txt", "w");
    for (int i = 0; i < ns; i++)
        fprintf(f, "%d|%s|%s\n", s[i].id, s[i].name, s[i].dept);
    fclose(f);

    f = fopen("books.txt", "w");
    for (int i = 0; i < nb; i++)
        fprintf(f, "%d|%s|%d|%d\n",
                b[i].id, b[i].title, b[i].total, b[i].available);
    fclose(f);

    f = fopen("borrow.txt", "w");
    for (int i = 0; i < nr; i++)
        fprintf(f, "%d|%d\n", borrow[i].sid, borrow[i].bid);
    fclose(f);

    f = fopen("queue.txt", "w");
    for (int i = 0; i < nq; i++)
        fprintf(f, "%d|%d\n", queue[i].sid, queue[i].bid);
    fclose(f);

    f = fopen("complaints.txt", "w");
    for (int i = 0; i < nc; i++)
        fprintf(f, "%d|%d|%s\n", c[i].id, c[i].priority, c[i].description);
    fclose(f);

    printf("Data saved!\n");
}

/* LOAD DATA */
void load() {
    FILE *f;
    char line[200];

    f = fopen("students.txt", "r");
    if (f) {
        while (ns < MAX && fgets(line, sizeof(line), f))
            if (sscanf(line, "%d|%49[^|]|%29[^\n]",
                       &s[ns].id, s[ns].name, s[ns].dept) == 3)
                ns++;
        fclose(f);
    }

    f = fopen("books.txt", "r");
    if (f) {
        while (nb < MAX && fgets(line, sizeof(line), f))
            if (sscanf(line, "%d|%49[^|]|%d|%d",
                       &b[nb].id, b[nb].title,
                       &b[nb].total, &b[nb].available) == 4)
                nb++;
        fclose(f);
    }

    f = fopen("borrow.txt", "r");
    if (f) {
        while (nr < MAX && fgets(line, sizeof(line), f))
            if (sscanf(line, "%d|%d", &borrow[nr].sid,
                       &borrow[nr].bid) == 2)
                nr++;
        fclose(f);
    }

    f = fopen("queue.txt", "r");
    if (f) {
        while (nq < MAX && fgets(line, sizeof(line), f))
            if (sscanf(line, "%d|%d", &queue[nq].sid,
                       &queue[nq].bid) == 2)
                nq++;
        fclose(f);
    }

    f = fopen("complaints.txt", "r");
    if (f) {
        while (nc < MAX && fgets(line, sizeof(line), f))
            if (sscanf(line, "%d|%d|%99[^\n]",
                       &c[nc].id, &c[nc].priority,
                       c[nc].description) == 3)
                nc++;
        fclose(f);
    }
}

/* MAIN */
int main() {
    int ch;
    load();

    do {
        printf("\n===== CAMPUSASSIST =====\n");
        printf("1.Add Student  2.Display Students\n");
        printf("3.Search Student  4.Delete Student\n");
        printf("5.Add Book  6.Display Books  7.Delete Book\n");
        printf("8.Issue Book  9.Return Book\n");
        printf("10.View Reservations  11.Cancel Reservation\n");
        printf("12.Add Complaint  13.Display Complaints\n");
        printf("14.Reports  15.Save  0.Exit\n");
        printf("Enter choice: ");

        ch = number();

        switch (ch) {
            case 1: addStudent(); break;
            case 2: displayStudents(); break;
            case 3: searchStudent(); break;
            case 4: deleteStudent(); break;
            case 5: addBook(); break;
            case 6: displayBooks(); break;
            case 7: deleteBook(); break;
            case 8: issueBook(); break;
            case 9: returnBook(); break;
            case 10: displayQueue(); break;
            case 11: cancelQueue(); break;
            case 12: addComplaint(); break;
            case 13: displayComplaints(); break;
            case 14: report(); break;
            case 15: save(); break;
            case 0: save(); break;
            default: printf("Invalid choice!\n");
        }
    } while (ch != 0);

    return 0;
}
