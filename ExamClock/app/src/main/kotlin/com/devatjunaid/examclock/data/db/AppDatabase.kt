package com.devatjunaid.examclock.data.db

import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase
import androidx.room.migration.Migration
import androidx.sqlite.db.SupportSQLiteDatabase

@Database(
    entities = [ExamEntity::class, TopicEntity::class, SessionEntity::class, StudyLogEntity::class, PracticeScoreEntity::class],
    version = 2,
    exportSchema = true,
)
abstract class AppDatabase : RoomDatabase() {
    abstract fun examDao(): ExamDao
    abstract fun topicDao(): TopicDao
    abstract fun sessionDao(): SessionDao
    abstract fun studyLogDao(): StudyLogDao
    abstract fun practiceScoreDao(): PracticeScoreDao

    companion object {
        /** v2 adds practice test results; existing exams, plans and history are kept. */
        val MIGRATION_1_2 = object : Migration(1, 2) {
            override fun migrate(db: SupportSQLiteDatabase) {
                db.execSQL(
                    "CREATE TABLE IF NOT EXISTS `practice_scores` (" +
                        "`id` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL, `examId` INTEGER NOT NULL, " +
                        "`title` TEXT NOT NULL, `score` REAL NOT NULL, `maxScore` REAL NOT NULL, " +
                        "`takenAt` INTEGER NOT NULL, `notes` TEXT NOT NULL, " +
                        "FOREIGN KEY(`examId`) REFERENCES `exams`(`id`) ON UPDATE NO ACTION ON DELETE CASCADE )",
                )
                db.execSQL("CREATE INDEX IF NOT EXISTS `index_practice_scores_examId` ON `practice_scores` (`examId`)")
            }
        }

        fun build(context: Context): AppDatabase =
            Room.databaseBuilder(context, AppDatabase::class.java, "exam_clock.db")
                .addMigrations(MIGRATION_1_2)
                .build()
    }
}
